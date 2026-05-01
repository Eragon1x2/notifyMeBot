import asyncio
from datetime import datetime

from aiogram import Bot
from sqlalchemy import select

from app.db.db import SessionLocal
from app.db.models import Event


async def check_events(bot: Bot) -> None:
    while True:
        async with SessionLocal() as session:
            result = await session.execute(
                select(Event).where(
                    Event.remind_at <= datetime.now(),
                    Event.is_notified.is_(False),
                )
            )

            events = result.scalars().all()

            for event in events:
                await bot.send_message(
                    chat_id=event.chat_id,
                    text=f"Напоминание: {event.title}",
                )

                event.is_notified = True

            await session.commit()

        await asyncio.sleep(60)
