import os
import emoji
import telebot
from time import sleep
from random import randint

from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv ('TELEGRAM_TOKEN')

bot = telebot.TeleBot (TOKEN)

@bot.message_handler (commands = ['start'])
def start (message):
    bot.send_message (message.chat.id, (emoji.emojize ('Olá! :waving_hand:', language = 'alias')))
    bot.send_message (message.chat.id, 'Sou um bot de "ADIVINHE O NÚMERO". Eu penso em um número aleatório entre determinados valores, e você tentar adivinhar qual é!')
    msg = bot.send_message (message.chat.id, (emoji.emojize ('Preparado? :fire:', language = 'alias')))
    bot.register_next_step_handler (msg, tentativa1)

def tentativa1 (message):

    if message.text == '/start':
        start (message)
        return

    bot.send_message (message.chat.id, 'Muito bem. Vamos lá!')

    p1 = randint(1, 100)

    msg = bot.send_message (message.chat.id, (emoji.emojize ('Qual número eu tô pensando entre 0 e 100? :thinking:', language = 'alias')))
    bot.register_next_step_handler (msg, finalizando, p1)

def finalizando (message, p1):

    if message.text == '/start':
        start (message)
        return

    bot.send_message(message.chat.id, 'PROCESSANDO...')
    sleep(3)

    try:
        a1 = int (message.text.strip())

        if a1 == p1:
            bot.send_message (message.chat.id, (emoji.emojize ('ACERTOU! :tada::tada::tada:', language = 'alias')))
        else:
            p2 = randint(1, 100)
            msg = bot.send_message (message.chat.id, (emoji.emojize (f'RESPOSTA ERRADA! :cross_mark: \n\nEu escolhi {p1} e não {a1}. \n\nGanhei :)', language = 'alias')))
            bot.register_next_step_handler (msg, finalizando,  p2)

    except ValueError:
        msg = bot.send_message(message.chat.id, 'Resposta inválida.\n\nDigite apenas números!')
        bot.register_next_step_handler (msg, finalizando, p1)



print ('Bot conectado!')
bot.infinity_polling()




