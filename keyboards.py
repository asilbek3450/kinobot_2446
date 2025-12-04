from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
import database as db
from loader import bot

admin_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="➕ Kanal qo'shish"),
            KeyboardButton(text="➖ Kanalni o'chirish"),
        ],
        [
            KeyboardButton(text="🎬 Kino qo'shish"),
            KeyboardButton(text="🗑️ Kino o'chirish"),
        ],
        [
            KeyboardButton(text="📂 Hammasini ko'rish"),
        ],
        [
            KeyboardButton(text="👥 Hamma userlarni ko'rish"),
            KeyboardButton(text="✂️ Userni chopish"),
        ],
        [
            KeyboardButton(text="📢 Reklama yuborish"),
        ]
    ],
    resize_keyboard=True
)

category_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="➕ Kategoriya qo'shish"),
            KeyboardButton(text="📂 Kategoriyalarni ko'rish"),
        ]
    ],
    resize_keyboard=True
)


kanalga_tekshirish_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="✅ Ha"),
            KeyboardButton(text="❌ Yo'q"),
        ]
    ],
    resize_keyboard=True
)

def get_category_keyboard():
    kategoriya = db.get_all_kategoriya()
    keyboard = []

    for k in kategoriya:
        keyboard.append([KeyboardButton(text=f"{k[0]}. {k[1]}")])

    keyboard.append([KeyboardButton(text="❌ Bekor qilish")])

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )


tasdiqlash_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="✅ Ha"),
            KeyboardButton(text="❌ Yo'q"),
        ]
    ],
    resize_keyboard=True
)
kanallar = db.get_all_channels()  # [(id, channel_id, channel_url), ...]
kanal_nomlari = []

# --- Kanal nomlarini olish ---
async def get_channel_names():
    global kanal_nomlari
    kanal_nomlari = []
    for kanal in kanallar:
        channel_id = kanal[1]
        try:
            chat = await bot.get_chat(chat_id=channel_id)
            kanal_nomlari.append(chat.title)
        except Exception as e:
            print(f"Xatolik {channel_id} uchun: {e}")
            kanal_nomlari.append("Noma'lum kanal")
    return kanal_nomlari

# --- Oddiy ReplyKeyboardMarkup ---
async def channels_keyboard():
    await get_channel_names()
    buttons = [[KeyboardButton(text=name)] for name in kanal_nomlari]
    keyboard = ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )
    return keyboard

# --- Inline keyboard (kanalga kirish tugmalari) ---
async def channels_inline_keyboard():
    await get_channel_names()
    kanallar = db.get_all_channels()  # [(id, channel_id, channel_url), ...]

    # Inline tugmalar yaratish (har bir kanal yangi qatorda)
    buttons = [
        [InlineKeyboardButton(text=name, url=kanal[2].strip())]
        for kanal, name in zip(kanallar, kanal_nomlari)
    ]

    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard
