
import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message, ReplyKeyboardMarkup,
    KeyboardButton
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

bot = Bot(token=TOKEN)
dp = Dispatcher()

models = {
    "Smart Lock 1": "Narx: 0 so'm",
    "Smart Lock 2": "Narx: 0 so'm",
    "Smart Lock 3": "Narx: 0 so'm",
    "Smart Lock 4": "Narx: 0 so'm",
    "Smart Lock 5": "Narx: 0 so'm"
}

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔐 Modellari")],
        [KeyboardButton(text="📸 Eshik rasmini yuborish")],
        [KeyboardButton(text="📞 Operator")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Assalomu alaykum!\n"
        "Smart Lock do'koniga xush kelibsiz!",
        reply_markup=menu
    )

@dp.message(F.text == "🔐 Modellari")
async def show_models(message: Message):
    text = "🔐 SMART LOCK MODELLARI\n\n"
    for name, price in models.items():
        text += f"{name}\n{price}\n\n"
    await message.answer(text)

@dp.message(F.text == "📸 Eshik rasmini yuborish")
async def ask_photo(message: Message):
    await message.answer(
        "Iltimos, eshigingiz rasmini yuboring."
    )

@dp.message(F.photo)
async def receive_photo(message: Message):
    if ADMIN_ID:
        await bot.send_photo(
            ADMIN_ID,
            message.photo[-1].file_id,
            caption=f"Mijoz: {message.from_user.full_name}"
        )
    await message.answer(
        "Rahmat! Eshik rasmingiz qabul qilindi. "
        "Mutaxassisimiz siz bilan bog'lanadi."
    )

@dp.message(Command("admin"))
async def admin(message: Message):
    if message.from_user.id != ADMIN_ID:
        return
    await message.answer(
        "Admin panelga xush kelibsiz!\n"
        "Modellar va narxlar keyingi bosqichda boshqariladi."
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
