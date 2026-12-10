import ast
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime

print("Starting Control Panel...", flush=True)

USERNAME = "anyone_opp"
DISPLAY_NAME = "no_one"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(BASE_DIR, "saved_codes")
os.makedirs(SCRIPTS_DIR, exist_ok=True)

REGISTRY_FILE = os.path.join(BASE_DIR, "registry.json")
AUTH_FILE = os.path.join(BASE_DIR, "security.json")
LOG_FILE = os.path.join(BASE_DIR, "system_logs.txt")
OS_NAME = "Android" if "ANDROID_ROOT" in os.environ else "Windows"


def write_log(text):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] [{OS_NAME}] {text}\n")


def load_codes():
    if os.path.exists(REGISTRY_FILE):
        try:
            with open(REGISTRY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass

    starter = os.path.join(SCRIPTS_DIR, "calculator.py")
    with open(starter, "w", encoding="utf-8") as f:
        f.write(
            'print("=== QUICK CALCULATOR ===")\n'
            'x = input("Enter math (e.g. 12 * 8): ")\n'
            'print("Answer:", eval(x))\n'
        )
    data = [{"title": "Quick Calculator", "file": "calculator.py", "runs": 0}]
    save_codes(data)
    return data


def save_codes(data):
    with open(REGISTRY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def hash_pw(pw, salt_hex):
    return hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt_hex), 100_000).hex()


def login():
    if not os.path.exists(AUTH_FILE):
        print(f"\n=== FIRST-TIME SETUP ({OS_NAME}) ===", flush=True)
        while True:
            p1 = input("Create Password: ").strip()
            if not p1:
                print("Password cannot be empty.")
                continue
            p2 = input("Confirm Password: ").strip()
            if p1 == p2:
                salt = os.urandom(16).hex()
                with open(AUTH_FILE, "w", encoding="utf-8") as f:
                    json.dump({"salt": salt, "hash": hash_pw(p1, salt)}, f)
                write_log("Password created.")
                break
            print("Passwords do not match. Try again.\n")

    with open(AUTH_FILE, "r", encoding="utf-8") as f:
        auth = json.load(f)

    print(f"\n=== LOGIN ({OS_NAME}) ===", flush=True)
    for tries in range(5, 0, -1):
        u = input("Username: ").strip()
        d = input("Display Name: ").strip()
        p = input("Password: ").strip()
        if u == USERNAME and d == DISPLAY_NAME and hash_pw(p, auth["salt"]) == auth["hash"]:
            print(f"\nWelcome back, {DISPLAY_NAME}!")
            write_log("Login successful.")
            return
        print(f"Wrong details! {tries - 1} tries left.\n")
    sys.exit("Too many failed attempts.")


def read_code():
    print("\nEnter/paste Python code below. Type END on a new line when done:")
    lines = []
    while True:
        line = input(f"{len(lines) + 1:02d} | ")
        if line.strip().upper() == "END":
            break
        lines.append(line)
    code = "\n".join(lines).strip()
    if not code:
        print("No code entered.")
        return None
    try:
        ast.parse(code)
        return code
    except SyntaxError as e:
        print(f"Syntax Error on line {e.lineno}: {e.msg}")
        if input("Save anyway? (y/n): ").strip().lower() == "y":
            return code
        return None


def main():
    codes = load_codes()
    login()

    while True:
        print("\n" + "=" * 52)
        print(f" CODE CONTROL PANEL | {DISPLAY_NAME} ({OS_NAME})")
        print("=" * 52)
        for i, item in enumerate(codes, 1):
            print(f" [{i}] {item['title']:<28} (Runs: {item.get('runs', 0)})")
        print("-" * 52)
        print(" [A] Add New Code     [M] Add More Lines   [E] Overwrite")
        print(" [V] View Code        [D] Delete Code      [L] View Logs")
        print(" [R] Reset Password    Exit")
        print("=" * 52)

        choice = input("Enter Serial Number to RUN, or option letter: ").strip()

        if choice == "0":
            write_log("Exited.")
            print("Goodbye!")
            break

        elif choice.isdigit() and 1 <= int(choice) <= len(codes):
            idx = int(choice) - 1
            item = codes[idx]
            path = os.path.join(SCRIPTS_DIR, item["file"])
            while True:
                print(f"\n*** RUNNING: {item['title']} ***")
                t0 = time.perf_counter()
                res = subprocess.run([sys.executable, path])
                dt = time.perf_counter() - t0
                item["runs"] = item.get("runs", 0) + 1
                save_codes(codes)
                write_log(f"Ran '{item['title']}' in {dt:.2f}s (exit {res.returncode})")
                print(f"*** FINISHED in {dt:.2f}s ***")
                if input("Press Enter for menu, or 'R' to run again: ").strip().lower() != "r":
                    break

        elif choice.lower() == "a":
            title = input("Enter title for this code: ").strip()
            if title:
                code = read_code()
                if code:
                    fname = f"code_{int(datetime.now().timestamp())}.py"
                    with open(os.path.join(SCRIPTS_DIR, fname), "w", encoding="utf-8") as f:
                        f.write(code + "\n")
                    codes.append({"title": title, "file": fname, "runs": 0})
                    save_codes(codes)
                    write_log(f"Added '{title}'")
                    print(f"Saved '{title}' at serial [{len(codes)}]!")

        elif choice.lower() == "m":
            n = input("Serial number to add more code to: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(codes):
                item = codes[int(n) - 1]
                path = os.path.join(SCRIPTS_DIR, item["file"])
                old_code = open(path, encoding="utf-8").read().rstrip()
                print("\n--- EXISTING CODE ---\n" + old_code + "\n---------------------")
                extra = read_code()
                if extra:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(old_code + "\n\n" + extra + "\n")
                    write_log(f"Added more lines to '{item['title']}'")
                    print("Updated!")
            else:
                print("Invalid serial number.")

        elif choice.lower() == "e":
            n = input("Serial number to overwrite: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(codes):
                item = codes[int(n) - 1]
                new_code = read_code()
                if new_code:
                    path = os.path.join(SCRIPTS_DIR, item["file"])
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(new_code + "\n")
                    write_log(f"Overwrote '{item['title']}'")
                    print("Overwritten!")
            else:
                print("Invalid serial number.")

        elif choice.lower() == "v":
            n = input("Serial number to view: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(codes):
                path = os.path.join(SCRIPTS_DIR, codes[int(n) - 1]["file"])
                print("\n" + open(path, encoding="utf-8").read())
                input("Press Enter to continue...")
            else:
                print("Invalid serial number.")

        elif choice.lower() == "d":
            n = input("Serial number to delete: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(codes):
                removed = codes.pop(int(n) - 1)
                path = os.path.join(SCRIPTS_DIR, removed["file"])
                if os.path.exists(path):
                    os.remove(path)
                save_codes(codes)
                write_log(f"Deleted '{removed['title']}'")
                print(f"Deleted '{removed['title']}'.")
            else:
                print("Invalid serial number.")

        elif choice.lower() == "l":
            print("\n--- RECENT LOGS ---")
            if os.path.exists(LOG_FILE):
                print("\n".join(open(LOG_FILE, encoding="utf-8").read().splitlines()[-10:]))
            input("\nPress Enter to continue...")

        elif choice.lower() == "r":
            if os.path.exists(AUTH_FILE):
                os.remove(AUTH_FILE)
            login()

        else:
            print("Invalid choice.")


main()
