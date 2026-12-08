import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")

parking_data = {
    "Tirupati": {
        "Railway Station": {"total": 100, "occupied": 72},
        "Bus Stand": {"total": 80, "occupied": 50},
        "Airport": {"total": 60, "occupied": 30}
    },
    "Bangalore": {
        "Railway Station": {"total": 120, "occupied": 90},
        "Bus Stand": {"total": 100, "occupied": 60}
    },
    "Hyderabad": {
        "Railway Station": {"total": 150, "occupied": 100},
        "Bus Stand": {"total": 100, "occupied": 70}
    }
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []

    for city in parking_data:
        keyboard.append(
            [InlineKeyboardButton(city, callback_data=f"city:{city}")]
        )

    await update.message.reply_text(
        "🚗 Smart Parking System\n\nSelect Your City:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    if data.startswith("city:"):
        city = data.split(":")[1]

        keyboard = []

        for area in parking_data[city]:
            keyboard.append(
                [InlineKeyboardButton(area, callback_data=f"area:{city}:{area}")]
            )

        await query.edit_message_text(
            f"📍 {city}\n\nSelect Area:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data.startswith("area:"):
        _, city, area = data.split(":")

        info = parking_data[city][area]

        total = info["total"]
        occupied = info["occupied"]
        available = total - occupied

        keyboard = [[
            InlineKeyboardButton(
                "✅ Reserve Slot",
                callback_data=f"reserve:{city}:{area}"
            )
        ]]

        await query.edit_message_text(
            f"🚗 Parking Status\n\n"
            f"City: {city}\n"
            f"Area: {area}\n\n"
            f"Total Slots: {total}\n"
            f"Occupied Slots: {occupied}\n"
            f"Available Slots: {available}",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data.startswith("reserve:"):
        _, city, area = data.split(":")

        await query.edit_message_text(
            f"✅ Reservation Successful\n\n"
            f"City: {city}\n"
            f"Area: {area}\n"
            f"Reservation ID: SP12345"
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    print("Smart Parking Bot Running...")
    app.run_polling()


if __name__ == "__main__":
    main()
