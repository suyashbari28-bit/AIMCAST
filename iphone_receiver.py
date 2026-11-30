"""Optional iPhone mirroring adapter for Aim Cast (Windows).

Aim Cast does not implement Apple's AirPlay protocol itself. This adapter
launches a separately installed iPhoneMirror Windows receiver and keeps its
process lifecycle separate from the existing Android/ADB/scrcpy session.
"""
from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Optional


class IPhoneMirrorAdapter:
    """Locate and launch the external iPhoneMirror receiver on Windows."""

    def __init__(self, executable_path: str | Path | None = None):
        self.executable_path = Path(executable_path).expanduser() if executable_path else None
        self.process: Optional[subprocess.Popen] = None

    @staticmethod
    def candidate_paths() -> list[Path]:
        candidates: list[Path] = []
        local = Path(os.environ.get("LOCALAPPDATA", ""))
        program_files = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        program_files_x86 = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
        candidates.extend([
            local / "Programs" / "iPhoneMirror" / "iPhoneMirror.exe",
            local / "iPhoneMirror" / "iPhoneMirror.exe",
            program_files / "iPhoneMirror" / "iPhoneMirror.exe",
            program_files_x86 / "iPhoneMirror" / "iPhoneMirror.exe",
        ])
        return candidates

    def locate(self) -> Optional[Path]:
        if self.executable_path and self.executable_path.is_file():
            return self.executable_path.resolve()
        for candidate in self.candidate_paths():
            if candidate.is_file():
                self.executable_path = candidate.resolve()
                return self.executable_path
        return None

    def set_executable(self, path: str | Path) -> bool:
        candidate = Path(path).expanduser()
        if not candidate.is_file() or candidate.suffix.lower() != ".exe":
            return False
        self.executable_path = candidate.resolve()
        return True

    def is_running(self) -> bool:
        return self.process is not None and self.process.poll() is None

    def start(self) -> tuple[bool, str]:
        if self.is_running():
            return True, "iPhone mirroring receiver is already running."

        executable = self.locate()
        if executable is None:
            return False, (
                "iPhoneMirror was not found. Install the Windows iPhoneMirror "
                "receiver, then select its iPhoneMirror.exe file in Aim Cast."
            )

        try:
            self.process = subprocess.Popen(
                [str(executable)],
                cwd=str(executable.parent),
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
            )
        except OSError as exc:
            self.process = None
            return False, f"Could not start iPhoneMirror: {exc}"

        return True, "iPhoneMirror receiver launched. Connect the iPhone using Screen Mirroring."

    def stop(self) -> tuple[bool, str]:
        if not self.is_running():
            self.process = None
            return True, "iPhone mirroring receiver is not running."

        assert self.process is not None
        try:
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=3)
            self.process = None
            return True, "iPhone mirroring receiver stopped."
        except (OSError, subprocess.TimeoutExpired) as exc:
            return False, f"Could not stop iPhoneMirror cleanly: {exc}"
