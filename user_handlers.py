from aiogram import Router
from aiogram.types import Message
from aiogram.filters.state import StateFilter
from aiogram.fsm.context import FSMContext

from database import get_kino_by_code, get_all_kategoriya, get_all_channels
from keyboards import channels_keyboard, channels_inline_keyboard
from loader import bot

router = Router()
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from loader import bot

# --- Funksiya 1: Foydalanuvchi kanallarga a'zo ekanligini tekshirish ---
async def check_user_channels(message: Message):
    user_id = message.from_user.id
    channels = get_all_channels()  # [(id, channel_id, channel_url), ...]
    
    not_joined = []

    for kanal in channels:
        channel_id = kanal[1]
        try:
            member = await bot.get_chat_member(chat_id=channel_id, user_id=user_id)
            if member.status not in ["member", "administrator", "creator"]:
                not_joined.append(channel_id)
        except Exception as e:
            print(f"Xatolik {channel_id} uchun: {e}")
            not_joined.append(channel_id)

    if not_joined:
        return False, not_joined
    else:
        return True, []

# --- Funksiya 2: Kino ma'lumotlarini yuborish ---
async def send_kino_info(message: Message, kino):
    file_id = kino[4]
    text = (
        f"🎬 Kino nomi: {kino[1]}\n"
        f"📚 Kategoriya: {kino[2]}\n"
        f"🌐 Til: {kino[5]}\n"
        f"🏳️ Davlat: {kino[6]}\n"
        f"📅 Yil: {kino[7]}"
    )
    await message.answer_video(video=file_id, caption=text)


# --- Handler: Kino kodi qabul qilinadi ---
@router.message(StateFilter("kino_kode"))
async def kino_kode_handler(message: Message, state: FSMContext):
    code = message.text.strip()

    # Kod validatsiya
    if len(code) != 4 or not code.isdigit():
        await message.answer("❌ Kino kodini to'g'ri kiriting! Masalan: 0001")
        return
    
    # Tekshirish: foydalanuvchi barcha kanallarga a'zo bo'lganmi
    all_joined, not_joined = await check_user_channels(message)

    if not all_joined:
        keyboard = await channels_inline_keyboard(not_joined)
        await message.answer(
            "❌ Siz barcha kanallarga a’zo bo‘lmagansiz. Iltimos, quyidagi kanallarga a’zo bo‘ling:",
            reply_markup=keyboard
        )
        return

    # Kino ma'lumotlarini yuborish
    try:
        kino = get_kino_by_code(code)
    except Exception as e:
        print("DB ERROR:", e)
        await message.answer("❌ Xatolik yuz berdi!")
        return

    if kino is None:
        await message.answer("❌ Kino topilmadi!")
        return

    await send_kino_info(message, kino)
    await state.clear()
