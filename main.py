
import telebot
import time
from datetime import datetime

TOKEN = '8426226285:AAGCaNPDtpE9e435HeUvKs02GqSdPex3o-8'
CANAL_ID = '@SinaisCassange'

bot = telebot.TeleBot(TOKEN)

sinais_programados = {
    "09:00": ["EUR/USD | ALTA | 1 minuto", "USD/JPY | BAIXA | 1 minuto", "GBP/USD | ALTA | 1 minuto"],
    "12:00": ["EUR/JPY | BAIXA | 1 minuto", "AUD/USD | ALTA | 1 minuto", "USD/CAD | BAIXA | 1 minuto"],
    "15:00": ["EUR/USD | ALTA | 1 minuto", "GBP/USD | BAIXA | 1 minuto", "USD/JPY | ALTA | 1 minuto"],
    "18:00": ["EUR/JPY | BAIXA | 1 minuto", "AUD/USD | ALTA | 1 minuto", "USD/CAD | BAIXA | 1 minuto"],
    "21:00": ["EUR/USD | ALTA | 1 minuto", "GBP/USD | BAIXA | 1 minuto", "USD/JPY | ALTA | 1 minuto"]
}

def enviar_sinais(horario):
    sinais = sinais_programados.get(horario, [])
    for sinal in sinais:
        bot.send_message(CANAL_ID, f"SINAL 🔔\n{sinal}")

print("Bot iniciado...")
while True:
    agora = datetime.now().strftime("%H:%M")
    if agora in sinais_programados:
        enviar_sinais(agora)
        time.sleep(60)
    time.sleep(10)
