import json
import logging
import os

from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]
MANAGER_CHAT_ID = int(os.environ["MANAGER_CHAT_ID"])

MAP_FILE = "message_map.json"


def load_map() -> dict:
    try:
        with open(MAP_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_map(data: dict) -> None:
    with open(MAP_FILE, "w") as f:
        json.dump(data, f)


async def on_client_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    msg = update.message
    username = f"@{user.username}" if user.username else "нет username"

    # Форвардим сообщение клиента в группу менеджеров
    forwarded = await context.bot.forward_message(
        chat_id=MANAGER_CHAT_ID,
        from_chat_id=msg.chat_id,
        message_id=msg.message_id,
    )

    # Отправляем инфо о клиенте как ответ на форвард
    info_msg = await context.bot.send_message(
        chat_id=MANAGER_CHAT_ID,
        text=(
            f"👤 <b>{user.full_name}</b> ({username})\n"
            f"ID: <code>{user.id}</code>\n\n"
            f"↩️ Ответьте на <i>это</i> сообщение, чтобы написать клиенту."
        ),
        reply_to_message_id=forwarded.message_id,
        parse_mode="HTML",
    )

    # Сохраняем маппинг: оба ID (форвард + инфо) → client_id
    data = load_map()
    data[str(forwarded.message_id)] = user.id
    data[str(info_msg.message_id)] = user.id
    save_map(data)

    await msg.reply_text("✅ Сообщение получено. Менеджер ответит вам в ближайшее время.")


async def on_manager_reply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg = update.message
    if not msg.reply_to_message:
        return

    reply_to_id = str(msg.reply_to_message.message_id)
    data = load_map()

    if reply_to_id not in data:
        return  # Ответ на неизвестное сообщение — игнорируем

    client_id = data[reply_to_id]

    try:
        if msg.text:
            await context.bot.send_message(chat_id=client_id, text=msg.text)
        elif msg.photo:
            await context.bot.send_photo(
                chat_id=client_id,
                photo=msg.photo[-1].file_id,
                caption=msg.caption,
            )
        elif msg.document:
            await context.bot.send_document(
                chat_id=client_id,
                document=msg.document.file_id,
                caption=msg.caption,
            )
        elif msg.voice:
            await context.bot.send_voice(chat_id=client_id, voice=msg.voice.file_id)
        elif msg.sticker:
            await context.bot.send_sticker(chat_id=client_id, sticker=msg.sticker.file_id)
        else:
            await msg.reply_text("⚠️ Тип файла не поддерживается для пересылки.")
            return

        await msg.reply_text("✅ Ответ отправлен клиенту.")
        logger.info(f"Менеджер ответил клиенту {client_id}")

    except Exception as e:
        await msg.reply_text(f"❌ Ошибка отправки клиенту: {e}")
        logger.error(f"Ошибка отправки клиенту {client_id}: {e}")


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()

    # Сообщения из личных чатов = сообщения от клиентов
    app.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE & ~filters.COMMAND,
            on_client_message,
        )
    )

    # Ответы менеджеров в группе = ответы клиентам
    app.add_handler(
        MessageHandler(
            filters.Chat(MANAGER_CHAT_ID) & filters.REPLY & ~filters.COMMAND,
            on_manager_reply,
        )
    )

    logger.info("Бот запущен. Ожидание сообщений...")
    app.run_polling()


if __name__ == "__main__":
    main()
