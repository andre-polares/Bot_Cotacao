import os
import telebot
import emoji
from telebot import types
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv ('TELEGRAM_TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler (commands = ['start'])
def start (message):

    teclado = types.InlineKeyboardMarkup ()

    real = types.InlineKeyboardButton ('Real para Dólar', callback_data = 'brl')
    euro = types.InlineKeyboardButton ('Real para Euro', callback_data='eur')

    teclado.add (real)
    teclado.add (euro)

    bot.send_message (message.chat.id, (emoji.emojize ('Olá! :waving_hand: Bem-vindo ao seu bot conversor de moedas.')))
    bot.send_message (message.chat.id, ('Escolha uma das opções abaixo:'), reply_markup = teclado)

@bot.callback_query_handler (func=lambda call: True)
def resposta_botoes (call):

    bot.answer_callback_query (call.id)

    if call.data == 'brl':
        msg = bot.send_message (call.message.chat.id, 'Digite o valor que deseja converter: ')
        bot.register_next_step_handler (msg, converter_real)

    elif call.data == 'eur':
        msg = bot.send_message (call.message.chat.id, 'Digite o valor que deseja converter: ')
        bot.register_next_step_handler (msg, converter_euro)

def converter_real (message):

    try:
        valor = float (message.text.replace (',', '.'))
        cotacao = 5.60
        resultado = valor / cotacao

        bot.send_message (message.chat.id, (f'R$ {valor:.2f} equivale a U$D {resultado:.2f}'))

    except ValueError:
        bot.send_message (message.chat.id, 'Digite apenas números válidos. Dê /start para começar novamente.')

def converter_euro (message):

    try:
        valor = float (message.text.replace (',', '.'))
        cotacao = 6
        resultado = valor / cotacao

        bot.send_message (message.chat.id, (f'R$ {valor:.2f} equivale a EUR {resultado:.2f}'))

    except ValueError:
        bot.send_message (message.chat.id, 'Digite apenas números válidos. Dê /start para começar novamente')

print ('Bot rodando...')
bot.polling()