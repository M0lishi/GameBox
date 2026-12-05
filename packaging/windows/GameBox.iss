#define VersionFile FileOpen(AddBackslash(SourcePath) + "..\version.txt")
#define AppVersion Trim(FileRead(VersionFile))
#call FileClose(VersionFile)

[Setup]
AppId={{9877FCF9-B4FE-46B3-838F-97C8703B9221}
AppName=GameBox
AppVersion={#AppVersion}
VersionInfoVersion={#AppVersion}
DefaultDirName={localappdata}\Programs\GameBox
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\GameBox.exe
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\..\dist
OutputBaseFilename=GameBox-{#AppVersion}-Setup-x64

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Files]
Source: "..\..\dist\GameBox.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\GameBox"; Filename: "{app}\GameBox.exe"

[Run]
Filename: "{app}\GameBox.exe"; Description: "{cm:LaunchProgram,GameBox}"; Flags: nowait postinstall skipifsilent
