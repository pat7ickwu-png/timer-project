# Python Countdown Timer

A command-line countdown timer application with pause/resume functionality and event logging.

## Features

- Set timer duration in seconds
- Displays countdown in MM:SS format
- **Press SPACE to pause the countdown**
- **Press SPACE again to resume**
- Shows "Time's up!" when finished
- **Logs all timer events to `timer.log`**

## Usage

Run the timer:
```bash
python timer.py
```

When prompted, enter the duration in seconds. The timer will count down and display the remaining time in MM:SS format. Press the spacebar at any time to pause or resume the countdown.

## Logging

All timer events are automatically logged to `timer.log` in the same directory:
- Timer start with duration
- Pause events (with remaining time)
- Resume events (with remaining time)
- Timer completion with total elapsed time
- Input errors and warnings

Example log entries:
```
2025-12-17 16:27:54 - INFO - Timer started with duration: 60 seconds
2025-12-17 16:28:15 - INFO - Timer paused at 39 seconds remaining
2025-12-17 16:28:20 - INFO - Timer resumed at 39 seconds remaining
2025-12-17 16:28:54 - INFO - Timer completed. Total elapsed time: 65.00 seconds
```

## Example

```
Enter timer duration in seconds: 60
Timer set for 60 seconds. Starting countdown...
Press SPACE to pause/resume

Time remaining: 00:59
```

Press SPACE during countdown to pause:
```
[PAUSED] Press SPACE to resume
```
