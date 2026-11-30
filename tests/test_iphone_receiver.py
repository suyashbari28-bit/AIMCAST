import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from iphone_receiver import IPhoneMirrorAdapter


class IPhoneMirrorAdapterTests(unittest.TestCase):
    def test_set_executable_accepts_existing_exe(self):
        with tempfile.TemporaryDirectory() as folder:
            exe = Path(folder) / "iPhoneMirror.exe"
            exe.write_bytes(b"test")
            adapter = IPhoneMirrorAdapter()
            self.assertTrue(adapter.set_executable(exe))
            self.assertEqual(adapter.locate(), exe.resolve())

    def test_set_executable_rejects_missing_file(self):
        adapter = IPhoneMirrorAdapter()
        self.assertFalse(adapter.set_executable(Path("missing-iPhoneMirror.exe")))

    def test_start_reports_missing_receiver(self):
        adapter = IPhoneMirrorAdapter()
        with patch.object(adapter, "locate", return_value=None):
            ok, message = adapter.start()
        self.assertFalse(ok)
        self.assertIn("was not found", message)

    def test_start_launches_selected_receiver(self):
        with tempfile.TemporaryDirectory() as folder:
            exe = Path(folder) / "iPhoneMirror.exe"
            exe.write_bytes(b"test")
            adapter = IPhoneMirrorAdapter(exe)
            fake_process = MagicMock()
            fake_process.poll.return_value = None
            with patch("iphone_receiver.subprocess.Popen", return_value=fake_process) as popen:
                ok, _ = adapter.start()
            self.assertTrue(ok)
            popen.assert_called_once()
            self.assertTrue(adapter.is_running())

    def test_stop_terminates_running_receiver(self):
        adapter = IPhoneMirrorAdapter()
        fake_process = MagicMock()
        fake_process.poll.return_value = None
        adapter.process = fake_process
        ok, _ = adapter.stop()
        self.assertTrue(ok)
        fake_process.terminate.assert_called_once()
        fake_process.wait.assert_called_once_with(timeout=5)
        self.assertIsNone(adapter.process)


if __name__ == "__main__":
    unittest.main()
