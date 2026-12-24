import asyncio
import logging

from aiogram import Bot, Dispatcher

import admin
import user
from config import BOT_TOKEN


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    # admin router birinchi turadi, aks holda admin xabarlari user routerga tushib qoladi
    dp.include_routers(admin.router, user.router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
