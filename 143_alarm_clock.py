"""
Project 143: Terminal Alarm Clock
Concepts: datetime comparison, time sleep polling, audio/visual alerts.
"""
import datetime
import time

def main():
    print("=== SIMPLE ALARM CLOCK ===")
    alarm_time_str = input("Set alarm time (HH:MM in 24h format, e.g. 15:30): ").strip()
    
    try:
        alarm_hour, alarm_min = map(int, alarm_time_str.split(":"))
    except ValueError:
        print("Invalid time format.")
        return

    print(f"Alarm set for {alarm_hour:02d}:{alarm_min:02d}. Waiting...")
    
    while True:
        now = datetime.datetime.now()
        if now.hour == alarm_hour and now.minute == alarm_min:
            print("\n" + "[ALERT]" * 20)
            print(" WAKE UP! ALARM IS RINGING! ")
            print("[ALERT]" * 20 + "\a")
            break
        time.sleep(2)

if __name__ == "__main__":
    main()
