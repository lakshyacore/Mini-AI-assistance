from datetime import datetime
from zoneinfo import ZoneInfo


def get_current_time():
    """Return the current date and time in Indian Standard Time."""

    try:
        current_time = datetime.now(ZoneInfo("Asia/Kolkata"))

        return current_time.strftime(
            "Current date: %A, %d %B %Y\n"
            "Current time: %I:%M:%S %p IST"
        )

    except Exception:
        return "Unable to retrieve the current time."
