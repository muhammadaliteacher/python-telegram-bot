from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, ReplyKeyboardRemove

import database as db
from config import ADMIN_ID
from keyboards import telefon_kb

router = Router()

class Royxat(StatesGroup):
    ism = State()
    telefon = State()

@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    user = await db.get_user(message.from_user.id)
    if user:
        await message.answer(f"Assalomu alaykum, {user['name']}! Murojaatingizni yozing.")
        return
    await message.answer("Assalomu alaykum! Ro'yxatdan o'tish uchun ismingizni kiriting:")
    await state.set_state(Royxat.ism)

@router.message(Royxat.ism, F.text)
async def ism_olish(message: Message, state: FSMContext):
    await state.update_data(ism=message.text)
    await message.answer("Telefon raqamingizni yuboring:", reply_markup=telefon_kb)
    await state.set_state(Royxat.telefon)

@router.message(Royxat.telefon, F.contact)
async def telefon_olish(message: Message, state: FSMContext):
    data = await state.get_data()
    phone = message.contact.phone_number
    await db.add_user(message.from_user.id, data["ism"], phone, message.from_user.username)
    await state.clear()

    await message.answer(
        "✅ Ro'yxatdan o'tdingiz! Endi murojaatingizni yozishingiz mumkin.",
        reply_markup=ReplyKeyboardRemove(),
    )
    await message.bot.send_message(ADMIN_ID, f"🆕 Yangi foydalanuvchi: {data['ism']} | {phone}")


@router.message(Royxat.telefon)
async def telefon_xato(message: Message):
    await message.answer("Iltimos, pastdagi tugma orqali raqamingizni yuboring 👇")


@router.message()
async def murojaat(message: Message):
    user = await db.get_user(message.from_user.id)
    if not user:
        await message.answer("Avval /start bosib ro'yxatdan o'ting.")
        return

    nusxa = await message.forward(ADMIN_ID)
    await db.save_message(nusxa.message_id, message.from_user.id)
    await message.answer("✅ Murojaatingiz yuborildi")