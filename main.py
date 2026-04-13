import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

from config import BOT_TOKEN, CHANNEL_1, CHANNEL_2
from db import save_user, get_user
from sheets import update_sheet

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart(deep_link=True))
async def start(message: types.Message):
    args = message.text.split(" ")
    tag = args[1] if len(args) > 1 else "no_tag"

    user_id = message.from_user.id

    save_user(user_id, tag)
    update_sheet(tag, "Переходы")

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Перейти в канал", url=CHANNEL_1)],
        [InlineKeyboardButton(text="Я подписался", callback_data="sub1")]
    ])

    await message.answer(
        "Подпишись на канал 👇\n\nПосле этого нажми кнопку",
        reply_markup=kb
    )


@dp.callback_query(lambda c: c.data == "sub1")
async def sub1(callback: types.CallbackQuery):
    user = get_user(callback.from_user.id)

    if not user:
        return

    if not user["sub1"]:
        update_sheet(user["tag"], "Подписки")
        user["sub1"] = True

    await callback.answer("Ок 👍")

    asyncio.create_task(send_second(callback.from_user.id))


async def send_second(user_id):
    await asyncio.sleep(300)

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Перейти во второй канал", url=CHANNEL_2)],
        [InlineKeyboardButton(text="Я подписался", callback_data="sub2")]
    ])

    await bot.send_message(
        user_id,
        "🔥 Подпишись на второй канал",
        reply_markup=kb
    )


@dp.callback_query(lambda c: c.data == "sub2")
async def sub2(callback: types.CallbackQuery):
    user = get_user(callback.from_user.id)

    if not user:
        return

    if not user["sub2"]:
        update_sheet(user["tag"], "Подписка по второму сообщению")
        user["sub2"] = True

    await callback.answer("Готово 🚀")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
