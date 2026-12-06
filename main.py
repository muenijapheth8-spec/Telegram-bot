import os, requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

def get_price(symbol):
    mapping = {"BTC":"bitcoin","ETH":"ethereum","SOL":"solana","DOGE":"dogecoin","USDT":"tether","BNB":"binancecoin","XRP":"ripple","ADA":"cardano"}
    coin = mapping.get(symbol.upper(), symbol.lower())
    try:
        r = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd", timeout=10)
        price = r.json()[coin]["usd"]
        return f"💰 {symbol.upper()} = ${price:,.2f}"
    except:
        return "❌ Coin not found. Try /price BTC"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi! 👋 I'm Japheth Crypto Bot.\n\nSend /price BTC to get Bitcoin price.\nSend /help for commands.")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Commands:\n/price BTC - Bitcoin price\n/price ETH - Ethereum price\n/price SOL - Solana price")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Use like this: /price BTC")
        return
    await update.message.reply_text(get_price(context.args[0]))

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"You said: {update.message.text}")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("price", price))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
print("Bot is running...")
app.run_polling()
