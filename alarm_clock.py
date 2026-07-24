import argparse
import sys
import time
from datetime import datetime, timedelta
from typing import Optional

try:
    import winsound
except ImportError:  # pragma: no cover - non-Windows fallback
    winsound = None


DATE_TIME_FORMAT = "%Y-%m-%d %H:%M"
TIME_ONLY_FORMAT = "%H:%M"


def resolve_alarm_datetime(value: str, now: Optional[datetime] = None) -> datetime:
    if now is None:
        now = datetime.now()

    try:
        dt = datetime.strptime(value, DATE_TIME_FORMAT)
    except ValueError:
        try:
            time_value = datetime.strptime(value, TIME_ONLY_FORMAT).time()
        except ValueError as exc:
            raise ValueError("Expected either 'YYYY-MM-DD HH:MM' or 'HH:MM'.") from exc

        candidate = datetime.combine(now.date(), time_value)
        if candidate <= now:
            candidate = datetime.combine(now.date() + timedelta(days=1), time_value)
        return candidate

    if dt <= now:
        raise ValueError("Alarm datetime must be in the future.")
    return dt


def play_alarm_sound() -> None:
    if winsound is not None:
        for frequency, duration in ((1000, 250), (1500, 250), (2000, 250)):
            winsound.Beep(frequency, duration)
            time.sleep(0.1)
        return

    for _ in range(3):
        sys.stdout.write("\a")
        sys.stdout.flush()
        time.sleep(0.2)


def run_alarm(target: str) -> None:
    alarm_dt = resolve_alarm_datetime(target)
    print(f"Alarm set for {alarm_dt.strftime('%Y-%m-%d %H:%M')}")

    while True:
        now = datetime.now()
        if now >= alarm_dt:
            print("Alarm ringing! Time to wake up.")
            play_alarm_sound()
            break
        time.sleep(1)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Set a CLI alarm clock")
    parser.add_argument("target", help="Alarm time as 'YYYY-MM-DD HH:MM' or 'HH:MM'")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        run_alarm(args.target)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
