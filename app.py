import asyncio
import os
from contextlib import asynccontextmanager
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

ROOT = Path(__file__).resolve().parent
APK_PATH = ROOT / "assets" / "ROSE_RUSSIA-912348.apk"
TOKEN = os.getenv("BOT_TOKEN")
PUBLIC_URL = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Add it in Render Environment Variables.")

bot = Bot(token=TOKEN)
dp = Dispatcher()


def keyboard():
    if not PUBLIC_URL:
        return None
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(
            text="📥 Скачать ROSES RUSSIA",
            url=f"{PUBLIC_URL}/download"
        )
    ]])


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🌹 Добро пожаловать в ROSES RUSSIA!\n\n"
        "Нажми кнопку ниже, чтобы скачать файл.",
        reply_markup=keyboard()
    )


@dp.message()
async def any_message(message: Message):
    await message.answer(
        "🌹 ROSES RUSSIA\nНажми кнопку ниже, чтобы скачать файл.",
        reply_markup=keyboard()
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(dp.start_polling(bot))
    try:
        yield
    finally:
        await dp.stop_polling()
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        await bot.session.close()


app = FastAPI(title="ROSES RUSSIA", lifespan=lifespan)


@app.get("/")
async def health():
    return {"status": "ok", "service": "ROSES RUSSIA"}


@app.get("/download")
async def download():
    if not APK_PATH.is_file():
        raise HTTPException(
            status_code=503,
            detail="APK is not installed yet. Add assets/ROSE_RUSSIA-912348.apk to the repository."
        )
    return FileResponse(
        APK_PATH,
        media_type="application/vnd.android.package-archive",
        filename="ROSE_RUSSIA-912348.apk"
    )
