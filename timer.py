import time
import sys
import msvcrt
import logging
from datetime import datetime


# Configure logging
logging.basicConfig(
    filename='timer.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)


def countdown_timer():
    """A countdown timer with pause/resume functionality using spacebar."""

    # Get timer duration from user
    try:
        duration = int(input("Enter timer duration in seconds: "))
        if duration <= 0:
            print("Please enter a positive number.")
            logging.warning(f"Invalid timer duration entered: {duration}")
            return
    except ValueError as e:
        print("Invalid input. Please enter a number.")
        logging.error(f"Invalid input error: {e}")
        return

    logging.info(f"Timer started with duration: {duration} seconds")
    print(f"\nTimer set for {duration} seconds. Starting countdown...")
    print("Press SPACE to pause/resume\n")

    remaining = duration
    paused = False
    start_time = datetime.now()

    # Countdown loop
    while remaining > 0:
        # Check for keyboard input
        if msvcrt.kbhit():
            key = msvcrt.getch()
            # Check if spacebar was pressed (space is b' ')
            if key == b' ':
                paused = not paused
                if paused:
                    logging.info(f"Timer paused at {remaining} seconds remaining")
                    print("\r[PAUSED] Press SPACE to resume" + " " * 30, end="", flush=True)
                else:
                    logging.info(f"Timer resumed at {remaining} seconds remaining")
                    # Clear the paused message and continue
                    mins, secs = divmod(remaining, 60)
                    time_format = f"{mins:02d}:{secs:02d}"
                    print(f"\rTime remaining: {time_format}" + " " * 20, end="", flush=True)

        # Only countdown if not paused
        if not paused:
            mins, secs = divmod(remaining, 60)
            time_format = f"{mins:02d}:{secs:02d}"
            print(f"\rTime remaining: {time_format}", end="", flush=True)
            time.sleep(1)
            remaining -= 1
        else:
            # Small sleep to prevent CPU spinning while paused
            time.sleep(0.1)

    # Timer finished
    end_time = datetime.now()
    elapsed = end_time - start_time
    print("\n\nTime's up!")
    logging.info(f"Timer completed. Total elapsed time: {elapsed.total_seconds():.2f} seconds")


if __name__ == "__main__":
    countdown_timer()
