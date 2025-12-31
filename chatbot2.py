from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import time


time.clock = time.time

chatbot = ChatBot('TuriBot')

entrenador = ChatterBotCorpusTrainer(chatbot)
entrenador.train("chatterbot.corpus.spanish")
entrenador.export_for_training("entrenamiento.json")



while True:
    try:
        bot_output = chatbot.get_response(input("> "))
        print("bot:", bot_output)
    except(EOFError, KeyboardInterrupt, SystemExit):
        break
