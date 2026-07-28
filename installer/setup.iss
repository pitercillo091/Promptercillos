; ============================================================
; Promptercillos — Instalador para Windows
; Usa Inno Setup 6 (gratis): https://jrsoftware.org/isinfo.php
; ============================================================

#define AppName       "Promptercillos"
#define AppVersion    "1.0"
#define AppPublisher  "SKA Logistik"
#define AppURL        ""
#define AppExeName    "Promptercillos.exe"
#define SourcePath    "E:\PROYECTOS HERMES\Promptercillos"

[Setup]
AppId={{B8F4A3D2-7E6C-4F1A-9D5B-3C8E2A71F046}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
AllowNoIcons=yes
OutputDir={#SourcePath}\installer
OutputBaseFilename=Promptercillos_Instalador_v{#AppVersion}
Compression=lzma
SolidCompression=yes
WizardStyle=modern
UninstallDisplayName={#AppName} v{#AppVersion}

; --- Pedir permisos de admin solo si hace falta ---
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=commandline

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el &Escritorio"; GroupDescription: "Accesos directos:"; Flags: checkedonce

[Files]
; El ejecutable principal
Source: "{#SourcePath}\dist\{#AppExeName}"; DestDir: "{app}"; Flags: ignoreversion
; Icono (por si acaso)
Source: "{#SourcePath}\assets\icon.ico"; DestDir: "{app}\assets"; Flags: ignoreversion

[Icons]
; Acceso directo en Menú Inicio
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExeName}"; IconFilename: "{app}\assets\icon.ico"
; Acceso directo en Escritorio
Name: "{commondesktop}\{#AppName}"; Filename: "{app}\{#AppExeName}"; IconFilename: "{app}\assets\icon.ico"; Tasks: desktopicon
; Acceso directo para desinstalar
Name: "{group}\Desinstalar {#AppName}"; Filename: "{uninstallexe}"

[Run]
; Ejecutar la app al terminar la instalación (opcional, preguntando)
Filename: "{app}\{#AppExeName}"; Description: "Ejecutar {#AppName} ahora"; Flags: nowait postinstall skipifsilent

[Code]
// Opcional: mostrar mensaje de bienvenida personalizado
procedure InitializeWizard;
begin
  WizardForm.Caption := 'Instalador de Promptercillos v{#AppVersion}';
end;
