import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.getenv("9174109815:AAFXb_GSkZ60pyB79EO8v1tcyHJVeoHPI0k")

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
        keyboard.append([
            InlineKeyboardButton(
                city,
                callback_data=f"city|{city}"
            )
        ])

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "🚗 Welcome to Smart Parking\n\nSelect City:",
        reply_markup=reply_markup
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    # City selection
    if data.startswith("city|"):
        city = data.split("|")[1]

        keyboard = []

        for area in parking_datakeyboard.append([
                InlineKeyboardButton(
                    area,
                    callback_data=f"area|{city}|{area}"
                )
            ])

        await query.edit_message_text(
            f"📍 {city}\n\nSelect Area:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # Area selection
    elif data.startswith("area|"):
        _, city, area = data.split("|")

        info = parking_data[city][area]
        available = info["total"] - info["occupied"]

        keyboard = [[
            InlineKeyboardButton(
                "✅ Reserve Slot",
                callback_data=f"reserve|{city}|{area}"
            )
        ]]

        await query.edit_message_text(
            f"🚗 Parking Information\n\n"
            f"City: {city}\n"
            f"Area: {area}\n\n"
            f"Total Slots: {info['total']}\n"
            f"Occupied Slots: {info['occupied']}\n"
            f"Available Slots: {available}",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # Reservation
    elif data.startswith("reserve|"):
        _, city, area = data.split("|")

        await query.edit_message_text(
            f"✅ Slot Reserved Successfully\n\n"
            f"City: {city}\n"
            f"Area: {area}\n"
            f"Reservation ID: SP12345\n\n"
            f"Show this ID at the parking entrance."
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    print("Smart Parking Bot Running...")

    app.run_polling()


if __name__ == "__main__":
    main()
