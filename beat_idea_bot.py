import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

API_TOKEN = "7932628821:AAHYDdOoMadM0MIujZRPTKDQvigNhnToMMM"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Жанры и их аккорды
chords_by_genre = {
    "Trap": [
        "Am – F – C – G",
        "C#m – A – E – B",
        "Fm – Db – Ab – Eb"
    ],
    "Drill": [
        "Em – G – F# – Bm",
        "Bm – A – G – F#m",
        "C#m – G#m – F#m – A"
    ],
    "Lo-Fi": [
        "Cmaj7 – Am7 – Dm7 – G7",
        "Fmaj7 – Em7 – A7 – Dm7",
        "Gmaj7 – Cmaj7 – D7 – Em7"
    ],
    "BoomBap": [
        "Dm7 – G7 – Cmaj7 – A7",
        "Am7 – Dm7 – G7 – Cmaj7",
        "Em7 – A7 – Dm7 – G7"
    ],
    "RnB": [
        "C#m7 – F#m7 – B7 – Emaj7",
        "G#m7 – C#m7 – F#7 – Bmaj7",
        "Fmaj7 – Gm7 – Am7 – Gm7"
    ],
    "Hyperpop": [
        "C – E – Am – F",
        "F – G – Am – Em",
        "D – Bm – G – A"
    ]
}

bpms = [70, 80, 90, 100, 120, 140, 160, 170]
moods = ["мрачный", "атмосферный", "энергичный", "спокойный", "меланхоличный", "эпичный"]

# Клавиатура с жанрами
genre_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Trap"), KeyboardButton(text="Drill")],
        [KeyboardButton(text="Lo-Fi"), KeyboardButton(text="BoomBap")],
        [KeyboardButton(text="RnB"), KeyboardButton(text="Hyperpop")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "🎶 Привет! Я бот-генератор идей для битов.\n"
        "Выбери жанр, и я подскажу аккорды, BPM и настроение.",
        reply_markup=genre_keyboard
    )

@dp.message(lambda msg: msg.text in chords_by_genre.keys())
async def idea(message: types.Message):
    genre = message.text
    chords = random.choice(chords_by_genre[genre])
    bpm = random.choice(bpms)
    mood = random.choice(moods)

    idea_text = f"""
🎲 Ваша идея для бита:

🎵 Жанр: {genre}
⏱ BPM: {bpm}
🎼 Аккорды: {chords}
✨ Настроение: {mood}
"""
    await message.answer(idea_text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
