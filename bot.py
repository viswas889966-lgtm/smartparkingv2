import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("9174109815:AAFXb_GSkZ60pyB79EO8v1tcyHJVeoHPI0k")

ADMIN_ID = 8857753587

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
