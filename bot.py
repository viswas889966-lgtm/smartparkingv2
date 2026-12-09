import os
import random

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID =8857753587

CITY, LOCATION, NAME = range(3)

cities = ["Tirupati", "Bangalore", "Hyderabad"]

locations = [
    "Mall",
    "College",
    "Hospital",
    "Railway Station",
    "Bus Stand"
]

slots = {
    "A1": True,
    "A2": True,
    "A3": False,
    "A4": True,
    "A5": False,
    "A6": True,
    "A7": False,
    "A8": True,
    "A9": True
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(city, callback_data=f"city:{city}")]
        for city in cities
    ]

    await update.message.reply_text(
        "🚗 Welcome to Smart Parking Bot\n\n🏙 Select Your City",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

    return CITY


async def city_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    city = query.data.split(":")[1]
    context.user_data["city"] = city

    keyboard = [
        [InlineKeyboardButton(place, callback_data=f"loc:{place}")]
        for place in locations
    ]

    await query.edit_message_text(
        f"🏙 Selected City: {city}\n\n📍 Select Location",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

    return LOCATION


async def location_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    location = query.data.split(":")[1]
    context.user_data["location"] = location

    keyboard = []

    for slot, available in slots.items():
        if available:
            keyboard.append([
                InlineKeyboardButton(
                    f"🟢 {slot}",
                    callback_data=f"slot:{slot}"
                )
            ])

    await query.edit_message_text(
        f"📍 {location}\n\n"
        f"🟢 Available Slots\n"
        f"Choose a Slot",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

    return NAME


async def slot_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    slot = query.data.split(":")[1]

    context.user_data["slot"] = slot

    await query.edit_message_text(
        f"✅ Slot {slot} Selected\n\n👤 Enter Your Name:"
    )

    return NAME


async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text

    city = context.user_data["city"]
    location = context.user_data["location"]
    slot = context.user_data["slot"]

    code = f"SPK-{random.randint(1000,9999)}"

    slots[slot] = False

    pass_text = f"""
✅ RESERVATION SUCCESSFUL

👤 Name: {name}

🏙 City: {city}
📍 Area: {location}

🅿 Slot: {slot}

🎟 Reservation ID:
{code}

✅ Show this pass at the gate
"""

    await update.message.reply_text(pass_text)

    admin_text = f"""
🚗 NEW RESERVATION

👤 Name: {name}

🏙 City: {city}
📍 Area: {location}

🅿 Slot: {slot}

🎟 ID: {code}
"""

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=admin_text
    )

    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ Booking Cancelled")
    return ConversationHandler.END


def main():
    app = Application.builder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CITY: [
                CallbackQueryHandler(city_selected, pattern="^city:")
            ],
            LOCATION: [
                CallbackQueryHandler(location_selected, pattern="^loc:")
            ],
            NAME: [
                CallbackQueryHandler(slot_selected, pattern="^slot:"),
                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    get_name
                ),
            ],
        },
        fallbacks=[
            CommandHandler("cancel", cancel)
        ],
    )

    app.add_handler(conv_handler)

    print("Smart Parking Bot Running...")
    app.run_polling()


if __name__ == "__main__":
    main()
