# CLI Alarm Clock

A simple Python command-line alarm clock with no web UI or database.

## Features

- Accepts either a full datetime in the format `YYYY-MM-DD HH:MM`
- Accepts a time-only value in the format `HH:MM`
- For time-only input, schedules the next upcoming occurrence
- Rejects past alarm times for full datetime input
- Plays an audible signal when the scheduled time arrives

## Usage

Run the alarm clock with a full datetime:

```bash
python alarm_clock.py "2026-07-24 10:30"
```

Run it with a time-only value:

```bash
python alarm_clock.py "10:30"
```

## Notes

- If the provided time is already in the past for the current day, the CLI schedules it for the next day.
- If a full datetime is in the past, the command exits with an error.
