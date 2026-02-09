import base64
from io import BytesIO
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
TOKEN = '8561221043:AAHqdQxgtNaK-0bHwqYSzYt4uJh7_JnCtFA'
API_KEY = "EJrY8QWeKO731NcdBOZdUHQs42wA89eycKDJ9FMV"
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    username = update.message.from_user.username
    qrcode=f"https://api.api-ninjas.com/v1/qrcode?data=https://t.me/{username}&format=png"
    headers = {'X-Api-Key': API_KEY}
    response = requests.get(qrcode, headers=headers)
    bio = BytesIO(base64.b64decode(response.text.strip()))
    await update.message.reply_photo(photo=bio)
if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()