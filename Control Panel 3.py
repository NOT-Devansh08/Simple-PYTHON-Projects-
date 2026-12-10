import os
import platform
import shutil
import subprocess
import sys
import webbrowser
from datetime import datetime


class ControlPanel:
    def __init__(self):
        # Account details
        self.username = "anyone_opp"
        self.display_name = "no_one"
        self.password = ""

        # Store data files in the exact same folder as this script
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.prog_file = os.path.join(base_dir, "programs.txt")
        self.log_file = os.path.join(base_dir, "activity_log.txt")

        # Detect environment: Android (Pydroid 3) vs Windows (VS Code)
        self.is_android = (
            "ANDROID_ROOT" in os.environ or "ANDROID_DATA" in os.environ
        )
        self.os_name = "Android (Pydroid 3)" if self.is_android else "Windows"

        # Android Package Names (for Pydroid 3)
        self.android_apps = {
            "whatsapp": "com.whatsapp",
            "youtube": "com.google.android.youtube",
            "chrome": "com.android.chrome",
            "instagram": "com.instagram.android",
            "calculator": "com.google.android.calculator",
            "camera": "com.android.camera",
            "settings": "com.android.settings",
            "telegram": "org.telegram.messenger",
            "spotify": "com.spotify.music",
        }

        # Windows Desktop Commands (for VS Code)
        self.windows_apps = {
            "calculator": "calc.exe",
            "notepad": "notepad.exe",
            "chrome": "chrome",
            "settings": "ms-settings:",
            "cmd": "cmd.exe",
            "explorer": "explorer.exe",
        }

        self.programs = self.load_programs()

    # --- FILE HANDLING & LOGGING ---
    def write_log(self, message):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(f"[{now}] [{self.os_name}] {message}\n")

    def load_programs(self):
        if os.path.exists(self.prog_file):
            with open(self.prog_file, "r", encoding="utf-8") as f:
                data = f.read().splitlines()
            if data:
                return data
        return ["Calculator", "YouTube", "WhatsApp", "Chrome"]

    def save_programs(self):
        with open(self.prog_file, "w", encoding="utf-8") as f:
            for item in self.programs:
                f.write(item + "\n")

    # --- 1. PASSWORD SETUP & CONFIRMATION (MAX 5 TRIES) ---
    def setup_password(self):
        print(f"====== Control Panel ({self.os_name}) ======")
        while not self.password:
            self.password = input("Enter the password you want: ").strip()
            if not self.password:
                print("Password cannot be empty.")

        attempts = 5
        while attempts > 0:
            confirm = input(
                f"Re-enter your password to confirm ({attempts} tries left, or type 'q' to escape): "
            ).strip()

            if confirm == self.password:
                print("Password confirmed! Thanks for joining with us!")
                self.write_log("Password created and confirmed.")
                break
            elif confirm.lower() == "q":
                print("Setup canceled. Don't waste my time next time.")
                sys.exit()
            else:
                attempts -= 1
                if attempts > 0:
                    print(f"Passwords do not match. {attempts} tries remaining.")
                else:
                    print("Too many failed attempts. Setup locked. Goodbye.")
                    sys.exit()
        print("-" * 63)

    # --- 2. LOGIN CHECK (MAX 5 TRIES) ---
    def login(self):
        login_attempts = 5
        while login_attempts > 0:
            a = input("Enter your username: ").strip()
            b = input("Enter your display_name: ").strip()
            c = input("Enter your password: ").strip()

            if a == self.username and b == self.display_name and c == self.password:
                print(f"Login successful! Welcome back, {self.display_name}.")
                self.write_log(f"Login successful by {self.username}.")
                break
            else:
                login_attempts -= 1
                if login_attempts > 0:
                    print(f"Wrong details. {login_attempts} tries remaining.\n")
                else:
                    print("Maximum login attempts reached. Access denied. Goodbye.")
                    self.write_log("Account locked due to failed login attempts.")
                    sys.exit()

    # --- CROSS-PLATFORM PROGRAM LAUNCHER (ANDROID & WINDOWS) ---
    def open_program(self, app_name):
        clean_name = app_name.lower().strip()
        self.write_log(f"Opened '{app_name}'")

        # CASE 1: Running on Android (Pydroid 3)
        if self.is_android:
            if clean_name in self.android_apps:
                pkg = self.android_apps[clean_name]
                status = os.system(
                    f"monkey -p {pkg} -c android.intent.category.LAUNCHER 1 > /dev/null 2>&1"
                )
                if status == 0:
                    return

        # CASE 2: Running on Windows (VS Code)
        elif platform.system() == "Windows":
            if clean_name in self.windows_apps:
                try:
                    os.startfile(self.windows_apps[clean_name])
                    return
                except Exception:
                    pass  # Fall back to browser if local app isn't found

            if shutil.which(clean_name):
                subprocess.Popen([clean_name])
                return

        # CASE 3: Universal Fallback -> Open in Default Web Browser
        if "." in clean_name:
            url = clean_name if clean_name.startswith("http") else f"https://{clean_name}"
        else:
            url = f"https://www.{clean_name}.com"
        webbrowser.open(url)

    def show_logs(self):
        print("\n--- RECENT ACTIVITY LOGS ---")
        if os.path.exists(self.log_file):
            with open(self.log_file, "r", encoding="utf-8") as f:
                logs = f.read().splitlines()
            for entry in logs[-5:]:
                print(entry)
        else:
            print("No logs recorded yet.")

    # --- CONTROL PANEL OPTION BAR ---
    def start_dashboard(self):
        print("\nLoading secret dashboard...")
        print(f"System unlocked on {self.os_name}.")

        while True:
            print("\n" + "=" * 45)
            print(f"CONTROL PANEL - {self.display_name} [{self.os_name}]")
            print("=" * 45)
            for idx, prog in enumerate(self.programs, 1):
                print(f"[{idx}] Open {prog}")
            print("-" * 45)
            print("[A] Add a New Program Name")
            print("[D] Delete a Program")
            print("[L] View Activity Logs")
            print("[0] Exit")
            print("=" * 45)

            choice = input(
                "Type a number (e.g. 1) to OPEN, 'A' to Add, 'D' to Delete, 'L' for Logs, or '0' to Exit: "
            ).strip()

            if choice == "0":
                self.write_log("User exited Control Panel.")
                print("Goodbye!")
                break
            elif choice.lower() == "a":
                prog_name = input(
                    "Enter a name for this program (e.g., Notepad, Spotify, github.com): "
                ).strip()
                if prog_name:
                    self.programs.append(prog_name)
                    self.save_programs()
                    self.write_log(f"Added '{prog_name}'")
                    print(
                        f"\n--> {prog_name} added at serial number [{len(self.programs)}]!"
                    )
                else:
                    print("\n--> Error: Name cannot be empty.")
            elif choice.lower() == "d":
                del_choice = input("Enter the serial number to delete: ").strip()
                if del_choice.isdigit() and 1 <= int(del_choice) <= len(self.programs):
                    removed = self.programs.pop(int(del_choice) - 1)
                    self.save_programs()
                    self.write_log(f"Deleted '{removed}'")
                    print(f"\n--> Removed '{removed}' from the list.")
                else:
                    print("\n--> Invalid serial number!")
            elif choice.lower() == "l":
                self.show_logs()
            elif choice.isdigit():
                num = int(choice)
                if 1 <= num <= len(self.programs):
                    target = self.programs[num - 1]
                    print(f"\n--> Launching {target}...")
                    self.open_program(target)
                else:
                    print(
                        f"\n--> Invalid number! Please choose between 1 and {len(self.programs)}."
                    )
            else:
                print(
                    "\n--> Invalid input! Type a serial number (1, 2, 3...), 'A', 'D', 'L', or '0'."
                )


if __name__ == "__main__":
    app = ControlPanel()
    app.setup_password()
    app.login()
    app.start_dashboard()
