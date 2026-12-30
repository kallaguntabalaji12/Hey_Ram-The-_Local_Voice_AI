import re
import subprocess
import time
import urllib.parse
import urllib.request
import webbrowser
from datetime import datetime
from pathlib import Path
import pyautogui
import pygetwindow as gw


def open_website(url: str) -> str:
    """Open a website in the default web browser."""
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opened {url} in your browser."


def open_application(app_name: str) -> str:
    """Open a local application on the computer (e.g., notepad, calculator, chrome, edge)."""
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "chrome": "chrome",
        "edge": "msedge",
    }
    target = apps.get(app_name.lower(), app_name)
    try:
        subprocess.Popen(target, shell=True)
        return f"Launched {app_name}."
    except Exception as e:
        return f"Could not open {app_name}: {e}"


def close_application(app_name: str) -> str:
    """Close an open application or browser (e.g., chrome, edge, brave, firefox, notepad, calculator)."""
    apps = {
        "chrome": "chrome.exe",
        "browser": "chrome.exe",
        "edge": "msedge.exe",
        "brave": "brave.exe",
        "firefox": "firefox.exe",
        "notepad": "notepad.exe",
        "calculator": "CalculatorApp.exe",
    }
    target = apps.get(app_name.lower(), f"{app_name}.exe")
    result = subprocess.run(
        ["taskkill", "/F", "/IM", target],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        return f"Closed {app_name}."
    return f"Could not close {app_name} (it may not be running)."


def save_note(filename: str, content: str) -> str:
    """Create and save a text note on the user's Desktop."""
    desktop = Path.home() / "Desktop"
    file_path = desktop / f"{filename}.txt"
    file_path.write_text(content, encoding="utf-8")
    return f"Saved note to {file_path}."


def get_current_time() -> str:
    """Get the current local date and time."""
    return datetime.now().strftime("%I:%M %p on %A, %B %d")


def close_browser_tab(title: str = "") -> str:
    """Bring the browser window to the front and close its active tab.

    Args:
        title: Optional website or tab name to look for, such as 'YouTube'.
    """
    print(f"[Tool] Attempting to close tab: {title or 'active browser'}")
    search_terms = [title] if title else []
    search_terms += ["YouTube", "Chrome", "Edge", "Brave", "Firefox", "Opera"]

    for term in search_terms:
        if not term:
            continue
        windows = gw.getWindowsWithTitle(term)
        if windows:
            win = windows[0]
            try:
                if win.isMinimized:
                    win.restore()
                win.activate()
                time.sleep(0.3)
                pyautogui.click(win.left + (win.width // 2), win.top + 150)
                time.sleep(0.2)
                pyautogui.hotkey("ctrl", "w")
                print(f"[Tool] Sent Ctrl+W to: {win.title}")
                return f"Closed the {term} tab."
            except Exception as e:
                print(f"[Tool Error] {e}")
                return f"Found {term}, but could not close it: {e}"

    return "No matching browser window was found."


def play_youtube_video(topic: str) -> str:
    """Search YouTube and immediately open and play the top matching video.

    Args:
        topic: The song name, movie trailer, or video topic to play.
    """
    print(f"[Tool] Searching YouTube for: {topic}")
    try:
        query = urllib.parse.urlencode({"search_query": topic})
        url = f"https://www.youtube.com/results?{query}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req).read().decode("utf-8")
        video_ids = re.findall(r"watch\?v=(\S{11})", html)

        if video_ids:
            video_url = f"https://www.youtube.com/watch?v={video_ids[0]}"
            print(f"[Tool] Opening video: {video_url}")
            webbrowser.open(video_url)
            return f"Playing {topic} on YouTube."
        return f"Could not find a YouTube video for {topic}."
    except Exception as e:
        print(f"[Tool Error] {e}")
        return f"Failed to play {topic}: {e}"


def control_media(action: str) -> str:
    """Control playing video or music.

    Args:
        action: Must be one of 'play_pause', 'next', 'previous', or 'fullscreen'.
    """
    key_map = {
        "play_pause": "playpause",
        "next": "nexttrack",
        "previous": "prevtrack",
        "fullscreen": "f",
    }
    key = key_map.get(action.lower())
    if not key:
        return f"Unknown media action: {action}"
    pyautogui.press(key)
    return f"Executed media action: {action}."


def control_volume(action: str) -> str:
    """Adjust system speaker volume.

    Args:
        action: Must be one of 'up', 'down', or 'mute'.
    """
    action = action.lower()
    if action == "up":
        for _ in range(5):
            pyautogui.press("volumeup")
        return "Increased the volume."
    elif action == "down":
        for _ in range(5):
            pyautogui.press("volumedown")
        return "Decreased the volume."
    elif action == "mute":
        pyautogui.press("volumemute")
        return "Toggled mute."
    return f"Unknown volume action: {action}"