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
result = subprocess.run(
    ["powershell", "-NoProfile", "-Command", "[Environment]::GetFolderPath('Desktop')"],
    capture_output=True,
    text=True
)
if result.returncode != 0 or not result.stdout.strip():
    raise RuntimeError("Could not determine the Windows Desktop directory.")
DESKTOP_DIR = Path(result.stdout.strip())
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
        return True
    else:
        print("Failed to create dashboard shortcut:")
        print(result.stderr)
        return False

def create_desktop_start_shortcut():
    if not PYTHON.exists():
        raise FileNotFoundError("python.exe was not found in the Python installation directory.")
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
        return True
    else:
        print("Failed to create desktop shortcut:")
        print(result.stderr)
        return False
    

def create_startup_shortcut():
    if not PYTHONW.exists():
        raise FileNotFoundError("pythonw.exe was not found in the Python installation directory.")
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
        return True
    else:
        print("Failed to create shortcut:")
        print(result.stderr)
        return False 

def remove_startup_shortcut():
    if SHORTCUT_PATH.exists():
        SHORTCUT_PATH.unlink()
        print("Automatic startup disabled.")
    else:
        print("No startup shortcut found.")

def launch_monitor():
    if not PYTHONW.exists():
        raise FileNotFoundError("pythonw.exe was not found in the Python installation directory.")
    subprocess.Popen(
        [str(PYTHONW), str(MAIN_FILE)],
        cwd=PROJECT_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
def setup_application():
    if not create_startup_shortcut():
        return
    if not create_desktop_start_shortcut():
        remove_startup_shortcut()
        return
    if not create_dashboard_shortcut():
        print("Warning: Dashboard shortcut could not be created. You can still access the dashboard manually.")
    launch_monitor()

if __name__ == "__main__":
    setup_application()
