#define MyAppName "Aim Cast"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Aim Cast"
#define MyAppExeName "AimCast.exe"

[Setup]
AppId={{B41C81AE-4C73-4B13-9B5D-4A1F6F9A1C30}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\Aim Cast
DefaultGroupName=Aim Cast
UninstallDisplayIcon={app}\assets\AimCast.ico
OutputDir=..\release
OutputBaseFilename=AimCast_Setup_v1.0.0
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
SetupIconFile=..\assets\AimCast.ico
ArchitecturesInstallIn64BitMode=x64
PrivilegesRequired=admin
DisableProgramGroupPage=yes

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "..\dist\AimCast\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Aim Cast"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\assets\AimCast.ico"
Name: "{autodesktop}\Aim Cast"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\assets\AimCast.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch Aim Cast"; Flags: nowait postinstall skipifsilent
