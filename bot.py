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
ADMIN_ID = 8857753587

CITY, LOCATION, NAME = range(3)

cities = [
    "Tirupati",
    "Bangalore",
    "Hyderabad"
]

location_slots = {
    "Mall": {
        "A1": True,
        "A2": True,
        "A3": False
    },
    "College": {
        "B1": True,
        "B2": False,
        "B3": True
    },
    "Hospital": {
        "C1": True,
        "C2": False,
        "C3": False
    },
    "Railway Station": {
        "D1": True,
        "D2": True,
        "D3": False
    },
    "Bus Stand": {
        "E1": True,
        "E2": False,
        "E3": True
    }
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
        for place in location_slots.keys()
    ]

    await query.edit_message_text(
        f"🏙 City Selected: {city}\n\n📍 Select Parking Area",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

    return LOCATION


async def location_selected(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    location = query.data.split(":")[1]

    context.user_data["location"] = location

    slot_data = location_slots[location]

    keyboard = []

    for slot, available in slot_data.items():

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
        f"Select A Slot",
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

    pass_id = f"SP{random.randint(10000,99999)}"

    location_slots[location][slot] = False

    pass_message = f"""
✅ Reservation Successful

👤 Name: {name}

🏙 City: {city}
📍 Area: {location}

🅿 Slot: {slot}

🎟 Reservation ID:
{pass_id}

✅ Show this pass at the gate
"""

    await update.message.reply_text(pass_message)

    admin_message = f"""
🚗 NEW RESERVATION

👤 Name: {name}

🏙 City: {city}
📍 Area: {location}

🅿 Slot: {slot}

🎟 ID: {pass_id
