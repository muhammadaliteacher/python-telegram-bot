from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

import database as db
from config import ADMIN_ID
from keyboards import users_kb

router = Router()
# bu routerdagi hamma handlerlar faqat admin uchun ishlaydi
router.message.filter(F.from_user.id == ADMIN_ID)
router.callback_query.filter(F.from_user.id == ADMIN_ID)

class AdminYozish(StatesGroup):
    xabar = State()

@router.message(CommandStart())
async def admin_start(message: Message):
    await message.answer(
        "Salom, admin!\n\n"
        "/users — foydalanuvchilar ro'yxati\n"
        "Murojaatga javob berish uchun xabarga reply qiling."
    )

@router.message(Command("users"))
async def users_list(message: Message):
    users = await db.get_all_users()
    if not users:
        await message.answer("Hali hech kim ro'yxatdan o'tmagan.")
        return
    await message.answer(f"👥 Foydalanuvchilar: {len(users)} ta\nKimga yozamiz?", reply_markup=users_kb(users))

@router.callback_query(F.data.startswith("user_"))
async def user_tanlash(call: CallbackQuery, state: FSMContext):
    user_id = int(call.data.split("_")[1])
    user = await db.get_user(user_id)

    await state.set_state(AdminYozish.xabar)
    await state.update_data(user_id=user_id)
    await call.message.answer(f"✍️ {user['name']} ga xabaringizni yozing.\nBekor qilish: /cancel")
    await call.answer()

@router.message(Command("cancel"))
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("❌ Bekor qilindi")

@router.message(AdminYozish.xabar)
async def xabar_yuborish(message: Message, state: FSMContext):
    data = await state.get_data()
    await message.copy_to(data["user_id"])
    await state.clear()
    await message.answer("✅ Yuborildi")

@router.message(F.reply_to_message)
async def reply_javob(message: Message):
    user_id = await db.get_message_owner(message.reply_to_message.message_id)
    if not user_id:
        await message.answer("❗ Bu xabar qaysi foydalanuvchidan kelgani topilmadi.")
        return
    await message.copy_to(user_id)
    await message.answer("✅ Yuborildi")

@router.message()
async def boshqa(message: Message):
    await message.answer("Javob berish uchun xabarga reply qiling yoki /users dan foydalanuvchi tanlang.")