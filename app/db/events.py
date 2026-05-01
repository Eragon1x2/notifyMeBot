from datetime import datetime

from sqlalchemy import select

from app.db.db import SessionLocal
from app.db.models import Event


async def add_event(
    telegram_user_id: int,
    chat_id: int,
    title: str,
    event_time: datetime,
    remind_at: datetime,
) -> Event:
    async with SessionLocal() as session:
        event = Event(
            telegram_user_id=telegram_user_id,
            chat_id=chat_id,
            title=title,
            event_time=event_time,
            remind_at=remind_at,
        )

        session.add(event)
        await session.commit()
        await session.refresh(event)

        return event


async def delete_event(event_id: int) -> None:
    async with SessionLocal() as session:
        event = await session.get(Event, event_id)
        if event:
            await session.delete(event)
            await session.commit()
        return event


async def get_events(telegram_user_id: int) -> list[Event]:
    async with SessionLocal() as session:
        events = await session.execute(
            select(Event).where(
                Event.telegram_user_id == telegram_user_id,
                Event.is_notified.is_(False),
            )
        )
        return events.scalars().all()


async def get_events_history(telegram_user_id: int) -> list[Event]:
    async with SessionLocal() as session:
        events = await session.execute(
            select(Event).where(
                Event.telegram_user_id == telegram_user_id,
                Event.is_notified.is_(True),
            )
        )
        return events.scalars().all()
