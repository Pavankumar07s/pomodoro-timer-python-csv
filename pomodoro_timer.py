import time
import csv
from datetime import datetime

def pomodoro_timer(work_minutes=25, break_minutes=5, long_break_minutes=15, sessions_before_long_break=4):
    session_count = 0
    while True:
        session_count += 1
        print(f"--- Pomodoro Session {session_count} ---")
        start_time = datetime.now()
        print(f"Work for {work_minutes} minutes. Started at {start_time.strftime('%H:%M:%S')}")
        time.sleep(work_minutes * 60) # Simulate work time
        end_time = datetime.now()
        print(f"Work session ended at {end_time.strftime('%H:%M:%S')}")
        log_session(start_time, end_time, "Work", work_minutes)

        if session_count % sessions_before_long_break == 0:
            print(f"Take a long break for {long_break_minutes} minutes.")
            time.sleep(long_break_minutes * 60) # Simulate long break
            log_session(datetime.now(), datetime.now(), "Long Break", long_break_minutes)
        else:
            print(f"Take a short break for {break_minutes} minutes.")
            time.sleep(break_minutes * 60) # Simulate short break
            log_session(datetime.now(), datetime.now(), "Short Break", break_minutes)

        input("Press Enter to start next session or Ctrl+C to quit.")

def log_session(start, end, session_type, duration_minutes):
    with open('pomodoro_log.csv', 'a', newline='') as csvfile:
        fieldnames = ['start_time', 'end_time', 'session_type', 'duration_minutes']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        # Write header only if file is empty
        csvfile.seek(0, 2) # Go to the end of the file
        if csvfile.tell() == 0:
            writer.writeheader()

        writer.writerow({
            'start_time': start.strftime('%Y-%m-%d %H:%M:%S'),
            'end_time': end.strftime('%Y-%m-%d %H:%M:%S'),
            'session_type': session_type,
            'duration_minutes': duration_minutes
        })
    print(f"Session logged: {session_type} from {start.strftime('%H:%M:%S')} to {end.strftime('%H:%M:%S')}")

if __name__ == "__main__":
    pomodoro_timer()
