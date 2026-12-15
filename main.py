from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
TOKEN = "AQUI_PON_TU_TOKEN_DEL_BOT"
PRODUCTOS = {
    "AIMBOT": {"nombre": "AIMBOT", "precio": "500 diamantes"},
    "VIP1": {"nombre": "MODIFICACION VIP", "precio": "1000 diamantes"},
    "VIP2": {"nombre": "MODIFICACION VIP 2", "precio": "500 diamantes"},
    "VIP3": {"nombre": "MODI 3", "precio": "300 diamantes"},
    "IPHONE": {"nombre": "MODIFICACION IPHONE", "precio": "600 diamantes"},
    "PANEL": {"nombre": "PANEL AUXILIAR VIP", "precio": "1000 diamantes"},
    "ATAJOS": {"nombre": "ATAJOS", "precio": "1000 diamantes"},
    "DATA": {"nombre": "DATA DE PAGA", "precio": "500 diamantes"},
    "MODULOS": {"nombre": "MODULOS VIPS", "precio": "700 diamantes"},
}
MENSAJE_PAGO = "🔥 {nombre} 🔥\n\nPrecio: {precio}\n\nPara comprarlo:\n1. Recarga a este ID: 2059144644\n2. Tomale captura\n3. Mandale la foto a: +19036181715\n\nLink de recarga: https://share.google/ca4W2laJpoCP0sQyG"
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("AIMBOT - 500 💎", callback_data="AIMBOT")],
        [InlineKeyboardButton("MODIFICACION VIP - 1000 💎", callback_data="VIP1")],
        [InlineKeyboardButton("MODIFICACION VIP 2 - 500 💎", callback_data="VIP2")],
        [InlineKeyboardButton("MODI 3 - 300 💎", callback_data="VIP3")],
        [InlineKeyboardButton("MODIFICACION IPHONE - 600 💎", callback_data="IPHONE")],
        [InlineKeyboardButton("PANEL AUXILIAR VIP - 1000 💎", callback_data="PANEL")],
        [InlineKeyboardButton("ATAJOS - 1000 💎", callback_data="ATAJOS")],
        [InlineKeyboardButton("DATA DE PAGA - 500 💎", callback_data="DATA")],
