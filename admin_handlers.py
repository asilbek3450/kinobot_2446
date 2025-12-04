from aiogram import Router, F
from aiogram.types import Message
from config import ADMINS
from keyboards import admin_keyboard, get_category_keyboard, tasdiqlash_kb, channels_keyboard
import database as db
from states import AddCategoryState, AddKinoState
from aiogram.fsm.context import FSMContext
from aiogram.filters.state import StateFilter

router = Router()


# --- ADMIN TEKSHIRUV FUNKSIYASI ---
def is_admin(user_id: int):
    return user_id in ADMINS


# --- KANAL QO‘SHISH ---
@router.message(F.text == "➕ Kanal qo'shish")
async def add_channel_handler(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return await message.answer("❌ Bu bo‘lim faqat adminlar uchun!")
    
    await message.answer("📥 Kanal ID va URL ni yuboring.\n\nFormat:\n`channel_id | kanal_url`")
    await state.set_state("add_channel")
    
    
@router.message(StateFilter("add_channel"))
async def add_channel(message: Message, state: FSMContext):
    kanal_id, kanal_url = message.text.strip().split("|")
    db.add_kanal(kanal_id, kanal_url)
    await state.clear()
    await message.answer("✅ Kanal muvaffaqiyatli qo‘shildi!")
    

# --- KANAL O‘CHIRISH ---
@router.message(F.text == "➖ Kanalni o'chirish")
async def delete_channel_handler(message: Message):
    if not is_admin(message.from_user.id):
        return await message.answer("❌ Faqat admin foydalanishi mumkin!")
    await message.answer("🗑 O‘chirmoqchi bo‘lgan kanal tanlang.", reply_markup=channels_keyboard())
    

@router.message(F.text == "➕ Kategoriya qo'shish")
async def add_category_start(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return await message.answer("❌ Ruxsat yo‘q!")

    await state.set_state(AddCategoryState.nomi)
    await message.answer("📚 Kategoriya nomini yuboring:")


@router.message(AddCategoryState.nomi)
async def add_category_finish(message: Message, state: FSMContext):
    db.add_kategory(message.text)
    await state.clear()
    await message.answer("✅ Kategoriya muvaffaqiyatli qo‘shildi!")



@router.message(F.text == "🎬 Kino qo'shish")
async def add_kino_start(message: Message, state: FSMContext):
    if not is_admin(message.from_user.id):
        return await message.answer("❌ Ruxsat yo‘q!")

    await state.set_state(AddKinoState.nomi)
    await message.answer("🎬 Kino nomini yuboring:")


@router.message(AddKinoState.nomi)
async def add_kino_nomi(message: Message, state: FSMContext):
    await state.update_data(nomi=message.text)

    await state.set_state(AddKinoState.kategoriya)
    await message.answer(
        "📚 Qaysi kategoriyaga qo‘shamiz?",
        reply_markup=get_category_keyboard()
    )



@router.message(AddKinoState.kategoriya)
async def add_kino_kategoriya(message: Message, state: FSMContext):
    if message.text == "❌ Bekor qilish":
        await state.clear()
        return await message.answer("❌ Bekor qilindi")

    try:
        kategoriya_id = int(message.text.split(".")[0])
    except:
        return await message.answer("❗ Iltimos, ro‘yxatdan tugma tanlang!")

    await state.update_data(kategoriya=kategoriya_id)

    await state.set_state(AddKinoState.code)
    await message.answer("🔢 Kino code ni yuboring:", reply_markup=None)


@router.message(AddKinoState.code)
async def add_kino_code(message: Message, state: FSMContext):
    await state.update_data(code=message.text)
    await state.set_state(AddKinoState.file_id)
    await message.answer("📁 Kinoni yuboring:")


@router.message(AddKinoState.file_id, F.video | F.document)
async def add_kino_file_id(message: Message, state: FSMContext):
    kino_id = message.video.file_id if message.video else message.document.file_id
    await state.update_data(file_id=kino_id)
    await state.set_state(AddKinoState.til)
    await message.answer("🌐 Kino tilini yuboring:")


@router.message(AddKinoState.til)
async def add_kino_til(message: Message, state: FSMContext):
    await state.update_data(til=message.text)
    await state.set_state(AddKinoState.davlat)
    await message.answer("🏳️ Kino davlatini yuboring:")


@router.message(AddKinoState.davlat)
async def add_kino_davlat(message: Message, state: FSMContext):
    await state.update_data(davlat=message.text)
    await state.set_state(AddKinoState.yil)
    await message.answer("📅 Kino yilini yuboring:")


@router.message(AddKinoState.yil)
async def add_kino_yil(message: Message, state: FSMContext):
    await state.update_data(yil=message.text)
    data = await state.get_data()
    admin_text = f"""🆕 YANGI KINO ma'lumotlaringiz to'g'rimi?\n
📚 Nom: {data['nomi']}\n
📚 Kategoriya: {data['kategoriya']}\n
🔢 Code: {data['code']}\n
🌐 Til: {data['til']}\n
🏳️ Davlat: {data['davlat']}\n
📅 Yil: {data['yil']}\n
"""
    await message.answer_video(video=data['file_id'], caption=admin_text, reply_markup=tasdiqlash_kb)
    await state.set_state(AddKinoState.tasdiqlash)
    
    
@router.message(AddKinoState.tasdiqlash)
async def add_kino_tasdiqlash(message: Message, state: FSMContext):
    if message.text == "✅ Ha":
        data = await state.get_data()
        db.add_kino(data['nomi'], data['kategoriya'], data['code'], data['file_id'], data['til'], data['davlat'], data['yil'])
        await state.clear()
        await message.answer("✅ Kino muvaffaqiyatli qo‘shildi!", reply_markup=admin_keyboard)
    else:
        await state.clear()
        await message.answer("❌ Bekor qilindi!")
        
        