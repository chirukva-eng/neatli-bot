import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# Токен берём из переменной окружения
API_TOKEN = os.getenv("BOT_TOKEN")
if not API_TOKEN:
    raise ValueError("❌ BOT_TOKEN не найден. Установи его в переменной окружения!")

# Создаём бота и диспетчер
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(Command("start"))
async def start(message: types.Message):
    welcome_text = (
        "Здравствуйте, нам очень приятно, что вы приобрели продукцию Neatli.\n\n"
        "Если у вас возникли вопросы, мы с радостью поможем решить его.\n\n"
        "Выберите интересующий вас вопрос из списка или напишите нам в канал группы поддержки."
    )

    # Кнопка
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Задать вопрос", url="https://t.me/neatli_support")]
    ])

    await message.answer(welcome_text, reply_markup=keyboard)

# Запуск бота
async def main():
    print("🤖 Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())