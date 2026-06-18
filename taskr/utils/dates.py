from datetime import date, timedelta

def resolve_due_filter(value):
    if value == "today":
        return date.today().isoformat()
    if value == "tomorrow":
        return (date.today() + timedelta(days=1)).isoformat()

    return value # assume it's already YYYY-MM-DD
