import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8757393669:AAGIlXLrHM2Hh5Sf6r3W_LGxkrFlZlZzqyA"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Главное меню
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📄 Создание документа")],
        [KeyboardButton(text="ℹ️ Помощь")]
    ],
    resize_keyboard=True
)

# Меню разделов
doc_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🚓 ППС")],
        [KeyboardButton(text="🔙 Назад")]
    ],
    resize_keyboard=True
)

# Меню ППС
pps_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📑 Постановление")],
        [KeyboardButton(text="📘 Приказ")],
        [KeyboardButton(text="📝 Протокол задержания")],
        [KeyboardButton(text="🔎 Протокол личного досмотра")],
        [KeyboardButton(text="🎤 Протокол опроса")],
        [KeyboardButton(text="📄 Распоряжение")],
        [KeyboardButton(text="🔙 Назад")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Добро пожаловать.\nВыберите нужный раздел:",
        reply_markup=main_menu
    )

@dp.message(F.text == "📄 Создание документа")
async def create_doc_handler(message: Message):
    await message.answer(
        "Выберите подраздел:",
        reply_markup=doc_menu
    )

@dp.message(F.text == "🚓 ППС")
async def pps_handler(message: Message):
    await message.answer(
        "Выберите тип документа:",
        reply_markup=pps_menu
    )

@dp.message(F.text == "📑 Постановление")
async def postanovlenie_handler(message: Message):
    await message.answer("Вы выбрали: Постановление.\nОтправьте данные или фото для создания документа.")

@dp.message(F.text == "📘 Приказ")
async def prikaz_handler(message: Message):
    await message.answer("Вы выбрали: Приказ.\nОтправьте данные или фото для создания документа.")

@dp.message(F.text == "📝 Протокол задержания")
async def zaderzhanie_handler(message: Message):
    await message.answer("Вы выбрали: Протокол задержания.\nОтправьте данные или фото для создания документа.")

@dp.message(F.text == "🔎 Протокол личного досмотра")
async def dosmotr_handler(message: Message):
    await message.answer("Вы выбрали: Протокол личного досмотра.\nОтправьте данные или фото для создания документа.")

@dp.message(F.text == "🎤 Протокол опроса")
async def opros_handler(message: Message):
    await message.answer("Вы выбрали: Протокол опроса.\nОтправьте данные или фото для создания документа.")

@dp.message(F.text == "📄 Распоряжение")
async def rasporyazhenie_handler(message: Message):
    await message.answer("Вы выбрали: Распоряжение.\nОтправьте данные или фото для создания документа.")

@dp.message(F.text == "ℹ️ Помощь")
async def help_handler(message: Message):
    await message.answer(
        "Этот бот помогает выбрать тип документа.\n"
        "Путь: Создание документа → ППС → нужный документ."
    )

@dp.message(F.text == "🔙 Назад")
async def back_handler(message: Message):
    await message.answer(
        "Возврат в главное меню.",
        reply_markup=main_menu
    )

@dp.message()
async def other_handler(message: Message):
    await message.answer(
        "Пожалуйста, выберите кнопку из меню.",
        reply_markup=main_menu
    )

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())