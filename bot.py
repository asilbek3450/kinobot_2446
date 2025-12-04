import asyncio
import logging
import os
from aiogram import F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from config import ADMINS
from database import create_all_tables, get_kino_by_code
from keyboards import admin_keyboard, get_category_keyboard, channels_inline_keyboard
from admin_handlers import router as admin_router
from user_handlers import router as user_router, check_user_channels
from loader import dp, bot

logging.basicConfig(level=logging.INFO)


dp.include_router(admin_router)
dp.include_router(user_router)

@dp.message(CommandStart())
async def command_start_handler(message: Message, state: FSMContext):
    user_id = message.from_user.id

    # Admin bo'lsa
    if user_id in ADMINS:
        await message.answer(
            f"Xush kelibsiz, {message.from_user.full_name}! 🎉",
            reply_markup=admin_keyboard
        )
        return

    # Tekshirish: foydalanuvchi barcha kanallarga a'zo bo'lganmi
    all_joined, not_joined = await check_user_channels(message)

    if not all_joined:
        # Inline keyboard bilan join tugmalari
        keyboard = await channels_inline_keyboard()
        await message.answer(
            "❌ Siz barcha kanallarga a’zo bo‘lmagansiz. Iltimos, quyidagi kanallarga a’zo bo‘ling:",
            reply_markup=keyboard
        )
        return

    # Agar foydalanuvchi barcha kanallarga a'zo bo'lsa
    user_text = (
        "🎬 *Kino topish uchun ikki yo‘ldan birini tanlang:*\n\n"
        "1️⃣ *Kerakli kino kodini kiriting* (Masalan: `A123`)\n"
        "2️⃣ *Yoki quyidagi kategoriyalardan birini tanlang* 👇"
    )
    await message.answer(
        user_text,
        parse_mode="Markdown",
        reply_markup=get_category_keyboard()
    )
    await state.set_state("kino_kode")


# @dp.message()
# async def kino_kode_handler(message: Message):
#     code = message.text
#     try:
#         kino = get_kino_by_code(code)
#         print(kino)
#         text = f"🎬 Kino nomi: {kino.nomi}\n📚 Kategoriya: {kino.kategoriya}\n🌐 Til: {kino.til}\n🏳️ Davlat: {kino.davlat}\n📅 Yil: {kino.yil}"
#         await message.answer_video(video=kino.file_id, caption=text)
#     except:
#         await message.answer("❌ Kino topilmadi!")
#         print(code)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    create_all_tables()
    asyncio.run(main())