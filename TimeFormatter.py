#TimeFormatter.py
def format_time(td):
    minutes = int(td.total_seconds()) // 60
    hour, minute = divmod(minutes, 60)
    suffix = "AM" if hour % 24 < 12 else "PM"
    return f"{(hour % 12) or 12}:{minute:02d} {suffix}"