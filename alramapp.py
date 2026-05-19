import time
from datetime import datetime
from playsound import playsound

def set_alarm():
    print("Welcome to the Alarm App!")
    alarm_time = input("Enter the time to set alarm in HH:MM format: ").strip()
    try:
        hour, minute = map(int, alarm_time.split(':'))
        if not (0 <= hour <= 23 and 0 <= minute <= 59):
            print("error: Invalid time format. Please enter time in HH:MM format.")
            return
    except ValueError:
        print("error: Invalid time format. Please enter time in HH:MM format.")
        return

    print(f"Alarm set for {alarm_time}. Waiting...")
    while True:
        now = datetime.now()
        if now.hour == hour and now.minute >= minute:
            print("Wake up! It's time!")
            playsound('mixkit-facility-alarm-sound-999.mp3')
            break
        time.sleep(5)

set_alarm()