import os
import platform
import shutil
import subprocess
import webbrowser
from datetime import datetime
from pathlib import Path
from urllib.parse import quote_plus

import pyautogui

SYSTEM = platform.system()  # Windows, Darwin or Linux


def open_app(app: str) -> str:
    app = app.strip()
    try:
        if SYSTEM == "Windows":
            os.startfile(app)
        elif SYSTEM == "Darwin":
            subprocess.Popen(["open", "-a", app])
        else:
            exe = shutil.which(app.replace(" ", "-")) or shutil.which(app)
            if not exe:
                return f"could not find {app}"
            subprocess.Popen([exe])
        return f"opening {app}"
    except Exception as e:
        return f"failed to open {app}: {e}"


def web_search(query: str) -> str:
    webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")
    return f"searching for {query}"


def type_text(text: str) -> str:
    pyautogui.write(text, interval=0.02)
    return "typed it"


def screenshot() -> str:
    folder = Path("screenshots")
    folder.mkdir(exist_ok=True)
    path = folder / f"shot_{datetime.now():%Y%m%d_%H%M%S}.png"
    pyautogui.screenshot(str(path))
    return f"saved {path}"


def volume_up() -> str:
    pyautogui.press("volumeup")
    return "volume up"


def volume_down() -> str:
    pyautogui.press("volumedown")
    return "volume down"


def mute() -> str:
    pyautogui.press("volumemute")
    return "muted"


def lock() -> str:
    if SYSTEM == "Windows":
        subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"])
    elif SYSTEM == "Darwin":
        subprocess.run(["pmset", "displaysleepnow"])
    else:
        subprocess.run(["loginctl", "lock-session"])
    return "locked"


def shutdown() -> str:
    if SYSTEM == "Windows":
        subprocess.run(["shutdown", "/s", "/t", "5"])
    else:
        subprocess.run(["shutdown", "-h", "now"])
    return "shutting down"


def restart() -> str:
    if SYSTEM == "Windows":
        subprocess.run(["shutdown", "/r", "/t", "5"])
    else:
        subprocess.run(["shutdown", "-r", "now"])
    return "restarting"


REGISTRY = {
    "open_app": open_app,
    "web_search": web_search,
    "type_text": type_text,
    "screenshot": screenshot,
    "volume_up": volume_up,
    "volume_down": volume_down,
    "mute": mute,
    "lock": lock,
    "shutdown": shutdown,
    "restart": restart,
}


def run(command: dict) -> str:
    fn = REGISTRY.get(command["name"])
    if fn is None:
        return "unknown command"
    return fn(**command.get("args", {}))
