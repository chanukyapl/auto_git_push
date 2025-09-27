#!/usr/bin/env python3
import os
import sys
import time
import subprocess
from datetime import datetime

COMMIT_PREFIX = "Auto commit"
LOG_FILE = "auto_git_push.log"
SLEEP_INTERVAL = 2
NOTIFY = True

def install_package(package):
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    except Exception as e:
        print(f"Failed to install {package}: {e}")
        sys.exit(1)

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
except ImportError:
    print("watchdog not found. Installing...")
    install_package("watchdog")
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler

try:
    from plyer import notification
except ImportError:
    print("plyer not found. Installing...")
    install_package("plyer")
    from plyer import notification

def check_git():
    try:
        subprocess.run(["git", "--version"], check=True, stdout=subprocess.PIPE)
    except Exception:
        print("Git is not installed or not in PATH.")
        sys.exit(1)

check_git()

REPO_PATH = os.getcwd()
if not os.path.isdir(os.path.join(REPO_PATH, ".git")):
    print(f"Not a git repository: {REPO_PATH}")
    sys.exit(1)

os.chdir(REPO_PATH)

def get_current_branch():
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True,
            text=True,
        )
        branch = result.stdout.strip()
        return branch
    except Exception as e:
        print(f"Error getting branch: {e}")
        return None

BRANCH = get_current_branch()
if not BRANCH:
    print("Could not detect branch.")
    sys.exit(1)

print(f"Watching repository '{REPO_PATH}' on branch '{BRANCH}'...")
with open(LOG_FILE, "a") as log:
    log.write(f"----- Script started at {datetime.now()} -----\n")

def notify_user(message):
    if NOTIFY:
        try:
            notification.notify(
                title="Auto Git Push",
                message=message,
                timeout=5
            )
        except Exception as e:
            print(f"Notification failed: {e}")

def git_push():
    try:
        diff = subprocess.run(["git", "diff", "--quiet"])
        staged = subprocess.run(["git", "diff", "--cached", "--quiet"])
        if diff.returncode == 0 and staged.returncode == 0:
            print("No changes detected. Waiting...")
            return

        commit_message = f"{COMMIT_PREFIX} {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        subprocess.run(["git", "add", "."])
        subprocess.run(["git", "commit", "-m", commit_message])
        subprocess.run(["git", "push", "origin", BRANCH])

        log_message = f"Pushed changes at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} with message: {commit_message}"
        print(log_message)
        with open(LOG_FILE, "a") as log:
            log.write(log_message + "\n")

        notify_user(log_message)
    except Exception as e:
        print(f"Error during push: {e}")

class ChangeHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        if ".git" in event.src_path:
            return
        git_push()

if __name__ == "__main__":
    event_handler = ChangeHandler()
    observer = Observer()
    observer.schedule(event_handler, REPO_PATH, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(SLEEP_INTERVAL)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()