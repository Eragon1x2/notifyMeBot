from app.db.models import Event


def format_events(events: list[Event], *, show_reminder: bool = True) -> str:
    lines = []

    for index, event in enumerate(events, start=1):
        event_time = event.event_time.strftime("%b %d, %Y at %H:%M")
        event_lines = [
            f"{index}. {event.title}",
            f"   Event time: {event_time}",
        ]

        if show_reminder:
            remind_at = event.remind_at.strftime("%b %d, %Y at %H:%M")
            event_lines.append(f"   Reminder: {remind_at}")

        lines.append("\n".join(event_lines))

    return "\n\n".join(lines)
