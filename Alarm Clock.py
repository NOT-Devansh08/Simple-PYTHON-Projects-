import datetime
import os
import time

alarm_time = input("Enter Alarm time in 12 hours format (HH:MM:SS)")
print(f"Alarm time set for {alarm_time}...")

while True:
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"Current time: {current_time}", end="\r")

    if current_time == alarm_time:
        print("\nWAKE UP! ALARM RINGING!")


        if os.name == "nt":
            import winsound

            for _ in range(5):
                winsound.Beep(1000, 500)
        else:
            for _ in range(5):
                os.system('afplay /System/Library/Sounds/Ping.aiff 2>/dev/null || spd-say"Wake up" 2>/dev/null')
                time.sleep(0.5)

        break
    time.sleep(1)                
