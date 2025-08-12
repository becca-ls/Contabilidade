import os
from datetime import datetime

import gspread
from google.oauth2.service_account import Credentials
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# ---- Carregar variáveis do .env ----
def load_env():
    if not os.path.exists(".env"):
        return
    with open(".env") as f:
        for line in f:
            if "=" in line and not line.startswith("#"):
                key, val = line.strip().split("=", 1)
                os.environ[key] = val

load_env()

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
SPREADSHEET_ID = os.environ.get("SPREADSHEET_ID")
GOOGLE_CREDENTIALS_JSON = os.environ.get("GOOGLE_CREDENTIALS_JSON", "credentials.json")

# ---- Conectar ao Google Sheets ----
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]
creds = Credentials.from_service_account_file(GOOGLE_CREDENTIALS_JSON, scopes=SCOPES)
gc = gspread.authorize(creds)
ws = gc.open_by_key(SPREADSHEET_ID).sheet1

HEADER = ["timestamp", "user_id", "tipo", "descricao", "valor", "moeda"]
if not ws.get_all_values():
    ws.append_row(HEADER)

# ---- Funções auxiliares ----
def parse_message(text):
    tokens = text.strip().split()
    tipo = "despesa"
    if tokens[0].lower() in ["receita", "despesa"]:
        tipo = tokens[0].lower()
        tokens = tokens[1:]
    descricao = " ".join(tokens[:-1])
    valor = float(tokens[-1].replace(",", "."))
    return tipo, descricao, valor

def append_row(user_id, tipo, descricao, valor, moeda="BRL"):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ws.append_row([ts, user_id, tipo, descricao, f"{valor:.2f}", moeda])

def calc_saldo():
    rows = ws.get_all_values()[1:]
    saldo = 0.0
    for r in rows:
        try:
            tipo = r[2].lower()
            valor = float(r[4].replace(",", "."))
            saldo += valor if tipo == "receita" else -valor
        except:
            pass
    return saldo

# ---- Handlers ----
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Envie: `descricao valor` para despesa\n"
        "Ou: `receita descricao valor` para receita\n"
        "Comando extra: /saldo",
        parse_mode="Markdown"
    )

async def saldo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Saldo atual: R$ {calc_saldo():.2f}")

async def add_entry(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        tipo, descricao, valor = parse_message(update.message.text)
        append_row(str(update.effective_user.id), tipo, descricao, valor)
        await update.message.reply_text(f"{tipo.title()} registrada: {descricao} - R$ {valor:.2f}")
    except Exception as e:
        await update.message.reply_text(f"Erro: {e}")

# ---- Main ----
def main():
    app = (
        ApplicationBuilder()
        .token(TELEGRAM_TOKEN)
        .connect_timeout(20)
        .read_timeout(20)
        .build()
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("saldo", saldo))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), add_entry))
    app.run_polling()

if __name__ == "__main__":
    main()
