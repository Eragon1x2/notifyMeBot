import asyncio

from aiogram import Bot, Dispatcher

from app.config import BOT_TOKEN
from app.db.db import Base, engine
from app.handlers.add_event import router as add_event_router
from app.handlers.cancel import router as cancel_router
from app.handlers.commands import router as commands_router
from app.handlers.delete import router as delete_router
from app.handlers.show_events import router as show_events_router
from app.handlers.history import router as show_history_router
from app.services.reminder import check_events


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def main() -> None:
    await init_db()

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(cancel_router)
    dp.include_router(show_events_router)
    dp.include_router(add_event_router)
    dp.include_router(delete_router)
    dp.include_router(commands_router)
    dp.include_router(show_history_router)

    asyncio.create_task(check_events(bot))

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
