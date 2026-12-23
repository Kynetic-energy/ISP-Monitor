from pathlib import Path
import os
import subprocess
import sys

PROJECT_DIR = Path(__file__).resolve().parent
PYTHONW = Path(sys.executable).with_name("pythonw.exe")
PYTHON = Path(sys.executable).with_name("python.exe")
MAIN_FILE = PROJECT_DIR / "main.py"
STARTUP_DIR = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup"
SHORTCUT_PATH = STARTUP_DIR / "ISP Monitor.lnk"
DESKTOP_DIR = Path(os.path.expandvars(r"%USERPROFILE%\OneDrive\Desktop"))
START_SHORTCUT_PATH = DESKTOP_DIR / "Start ISP Monitor.lnk"
DASHBOARD_SHORTCUT_PATH = DESKTOP_DIR / "ISP Monitor Dashboard.lnk"

def create_dashboard_shortcut():
    shortcut_script = f"""
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut('{DASHBOARD_SHORTCUT_PATH}')
    $shortcut.TargetPath = 'http://127.0.0.1:8000'
    $shortcut.Description = 'Open ISP Monitor Dashboard'
    $shortcut.Save()
    """
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", shortcut_script],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Dashboard shortcut created.")
    else:
        print("Failed to create dashboard shortcut:")
        print(result.stderr)

def create_desktop_start_shortcut():
    DESKTOP_DIR.mkdir(parents=True, exist_ok=True)

    shortcut_script = f"""
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut('{START_SHORTCUT_PATH}')
    $shortcut.TargetPath = '{PYTHON}'
    $shortcut.Arguments = '"{PROJECT_DIR / "setup.py"}"'
    $shortcut.WorkingDirectory = '{PROJECT_DIR}'
    $shortcut.Description = 'Start ISP Monitor'
    $shortcut.Save()
    """
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", shortcut_script],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Desktop Start shortcut created.")
    else:
        print("Failed to create desktop shortcut:")
        print(result.stderr)

def create_startup_shortcut():
    STARTUP_DIR.mkdir(parents=True, exist_ok=True)

    shortcut_script = f"""
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut('{SHORTCUT_PATH}')
    $shortcut.TargetPath = '{PYTHONW}'
    $shortcut.Arguments = '"{MAIN_FILE}"'
    $shortcut.WorkingDirectory = '{PROJECT_DIR}'
    $shortcut.Description = 'ISP Monitor'
    $shortcut.Save()
    """

    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", shortcut_script],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Startup shortcut created.")
    else:
        print("Failed to create shortcut:")
        print(result.stderr)

def remove_startup_shortcut():
    if SHORTCUT_PATH.exists():
        SHORTCUT_PATH.unlink()
        print("Automatic startup disabled.")
    else:
        print("No startup shortcut found.")

def is_startup_enabled():
    return SHORTCUT_PATH.exists()

def launch_monitor():
    with open(PROJECT_DIR / "debug-output.txt", "a") as output:
        with open(PROJECT_DIR / "debug-error.txt", "a") as error:
            subprocess.Popen(
                [str(PYTHONW), str(MAIN_FILE)],
                cwd=PROJECT_DIR,
                stdout=output,
                stderr=error
            )

def setup_application():
    create_startup_shortcut()
    create_desktop_start_shortcut()
    create_dashboard_shortcut()
    launch_monitor()

if __name__ == "__main__":
    setup_application()
    print("Desktop path:", DESKTOP_DIR)
