import os
import random

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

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

cities = [
    "Tirupati",
    "Bangalore",
    "Hyderabad"
]

locations = [
    "Mall",
    "College",
    "Hospital",
    "Railway Station",
    "Bus Stand"
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = []

    for city in cities:
        keyboard.append(
            [InlineKeyboardButton(city, callback_data=f"city:{city}")]
        )

    await update.message.reply_text(
        "🏙 Select Your City",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

    return CITY


async def city_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    city = query.data.split(":")[1]

    context.user_data["city"] = city

    keyboard = []

    for place in locations:
        keyboard.append(
            [InlineKeyboardButton(place, callback_data=f"loc:{place}")]
        )

    await query.edit_message_text(
        "📍 Select Parking Area",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

    return LOCATION


async def location_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    location = query.data.split(":")[1]

    context.user_data["location"] = location

    keyboard = [
        [
            InlineKeyboardButton("🟢 Slot A1", callback_data="slot:A1")
        ],
        [
            InlineKeyboardButton("🟢 Slot A2", callback_data="slot:A2")
        ],
        [
            InlineKeyboardButton("🟢 Slot A3", callback_data="slot:A3")
        ]
    ]

    await query.edit_message_text(
        f"✅ {location}\n\nChoose Available Slot",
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

    reservation_id = f"SP{random.randint(10000,99999)}"

    pass_text = f"""
✅ Reservation Successful

👤 Name: {name}

🏙 City: {city}

📍 Area: {location}

🅿 Slot: {slot}

🎫 Reservation ID:
{reservation_id}

✅ Show this pass at the gate
"""

    await update.message.reply_text(pass_text)

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"""
🚗 NEW RESERVATION

Name: {name}
City: {city}
Area: {location}
Slot: {slot}

ID: {reservation_id}
"""
    )

    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Cancelled")
    return ConversationHandler.END


def main():

    app = Application.builder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[
            CommandHandler("start", start)
        ],

        states={

            CITY: [
                CallbackQueryHandler(
                    city_selected,
                    pattern="^city:"
                )
            ],

            LOCATION: [
                CallbackQueryHandler(
                    location_selected,
                    pattern="^loc:"
                )
            ],

            NAME: [
                CallbackQueryHandler(
                    slot_selected,
                    pattern="^slot:"
                ),

                MessageHandler(
                    filters.TEXT & ~filters.COMMAND,
                    get_name
                )
            ]

        },

        fallbacks=[
            CommandHandler("cancel", cancel)
        ]
    )

    app.add_handler(conv_handler)

    print("Smart Parking Bot Running...")
    app.run_polling()


if __name__ == "__main__":
    main()
