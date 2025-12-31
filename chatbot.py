from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import time
import tkinter as tk
from tkinter import scrolledtext, ttk

time.clock = time.time


# Configuración del chatbot con respuesta predeterminada y umbral de similitud
chatbot = ChatBot(
    'TuriBot',
    read_only=True,
    logic_adapters=[
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': "Lo siento, todavía no me han enseñado eso. Puedes contactarte con nuestros asesores: +52 1 55 4496 2517",
            'maximum_similarity_threshold': 0.90
        }
    ]
)

conversacion = [

    "Hola", "¡Hola! ¿Cómo estás?",
    "¿Cómo estás?", "Estoy bien, gracias por preguntar. ¿Y tú?",
    "¿Cuál es tu nombre?", "Me llamo TuriBot. ¿En qué puedo ayudarte?",
    "¿Qué puedes hacer?",
    "Puedo responder preguntas sobre lugares turísticos en Hidalgo, recomendar actividades y más.",
    "¿De qué temas puedes hablar?",
    "Puedo hablar sobre turismo en Hidalgo, lugares naturales, cultura, comida y actividades de aventura.",

    "¿Has viajado alguna vez?", "No, pero tengo mucha información sobre lugares increíbles que puedes visitar.",
    "¿Me puedes recomendar un lugar bonito?", "Claro, dime qué tipo de lugares te gustan y te haré una recomendación.",
    "¿Cuáles son los lugares más visitados de Hidalgo?",
    "Algunos de los más visitados son Real del Monte, Huasca de Ocampo y la Huasteca Hidalguense.",

    "¿Dónde puedo encontrar comida típica?",
    "Puedes probar la barbacoa en Actopan, los pastes en Real del Monte y el mixiote en diversos mercados locales.",

    "¿Qué me recomiendas si me gusta la aventura?",
    "Te recomiendo hacer rafting en la Huasteca Hidalguense o explorar el Parque Nacional El Chico.",

    "Gracias", "¡De nada! Si tienes más preguntas, estaré aquí para ayudarte.",
    "Adiós", "¡Hasta luego! Espero haberte ayudado."

    "¿Qué regiones de Hidalgo puedo visitar?",
    "Puedes visitar la Huasteca, Sierra Gorda, Sierra Alta, Sierra Baja, Valle de Mezquital, Comarca Minera, Sierra de Tenango, Valle de Tulancingo, Cuenca de México, Altiplanicie Pulquera.",

    "¿Cuáles son los tipos de lugar que puedo visitar?",
    "Puedes visitar lugares culturales, de aventura, naturales o de entretenimiento.",

    "¿Qué tipo de espacio se pueden visitar?",
    "Existen lugares abiertos o cerrados.",

    "¿Qué tipo de itinerario puedo realizar en mi viaje?",
    "Puede ser lleno de actividades, intermedio o relajado.",

    "¿Durante qué temporada del año puedo viajar?",
    "Puedes viajar en primavera, verano, otoño o invierno.",

    "¿Durante qué horario se puede salir?",
    "Puedes salir en horarios como la mañana, tarde, noche o todo el día.",

    "¿Con qué presupuesto puedo hacer mi viaje?",
    "Puedes viajar con presupuestos desde MX$0 hasta MX$500 para un presupuesto bajo, de MX$500 a MX$3,000 para un presupuesto medio, o más de MX$3,000 para un presupuesto alto.",

    "¿Qué actividades puedo realizar en la Huasteca hidalguense?",
    "En la Huasteca hidalguense puedes realizar actividades como rafting, senderismo, visitas a cascadas, exploración de grutas y ecoturismo.",

    "¿Qué es la Comarca Minera?",
    "La Comarca Minera es una región de Hidalgo famosa por su historia minera. Puedes visitar pueblos como Real del Monte, donde puedes conocer la historia de la minería y disfrutar de su arquitectura colonial.",

    "¿Qué lugares naturales puedo visitar en Hidalgo?",
    "En Hidalgo puedes visitar el Parque Nacional de los Mármoles, la Reserva de la Biósfera de la Sierra Gorda, las Cascadas de Tzintzuntzan, el Cañón de la Peña del Águila, entre otros.",

    "¿Dónde puedo hacer ecoturismo en Hidalgo?",
    "Puedes hacer ecoturismo en lugares como la Sierra de Tenango, el Parque Nacional de los Mármoles y la Reserva de la Biósfera de la Sierra Gorda.",

    "¿Cuál es la mejor temporada para visitar los Valles de Mezquital?",
    "La mejor temporada para visitar los Valles de Mezquital es durante la primavera y verano, cuando puedes disfrutar del paisaje campestre y las actividades al aire libre.",

    "¿Qué tipo de comida puedo probar en Hidalgo?",
    "En Hidalgo puedes probar la barbacoa, los pastes, el mixiote, los tamales de venado y las diferentes variedades de pulque.",

    "¿Hay actividades para toda la familia en Hidalgo?",
    "Sí, puedes disfrutar de actividades como paseos en lancha, recorridos en tren por las minas, visitas a zoológicos y parques temáticos, y excursiones a grutas.",

    "¿Qué lugares culturales me recomienda visitar en Hidalgo?",
    "Puedes visitar el Museo del Ferrocarril en Pachuca, el Museo de Mineral del Chico, el Museo de Arte de Hidalgo, y las zonas arqueológicas de Xochicalco y Tula.",

    "¿Cuáles son los mejores lugares de aventura en Hidalgo?",
    "Los mejores lugares de aventura incluyen las Cascadas de El Chico, el Parque Nacional de los Mármoles, el Cañón de las Golondrinas y el rafting en la Huasteca.",

    "¿Qué actividades puedo realizar en la Sierra Gorda?",
    "En la Sierra Gorda puedes hacer senderismo, observación de fauna, ciclismo de montaña y explorar sus impresionantes cañones y cascadas.",

    "¿Dónde puedo ver la mejor vista panorámica de Hidalgo?",
    "La mejor vista panorámica se puede disfrutar en el Mirador de la Peña del Águila, en la Sierra de Tenango, o en el mirador de la presa de La Boca en el Valle de Mezquital.",

    "¿Qué lugares para disfrutar de la naturaleza ofrece Hidalgo?",
    "Hidalgo ofrece el Bosque de las Tres Marías, el Parque Nacional de los Mármoles, la Reserva de la Biósfera de la Sierra Gorda, y el Ecoturismo en la región de la Huasteca.",

    "¿Qué actividades recomendadas hay para un presupuesto bajo?",
    "Puedes realizar senderismo, visitar los pueblos mágicos como Real del Monte, disfrutar de parques y mercados locales, y explorar las cascadas y grutas.",

    "¿Dónde puedo practicar ciclismo de montaña en Hidalgo?",
    "En la Sierra de Tenango, el Parque Nacional de los Mármoles y la Sierra Gorda hay rutas ideales para practicar ciclismo de montaña."
]

entrenador = ListTrainer(chatbot)
entrenador.train(conversacion)

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Chatbot TuriBot")
ventana.geometry("600x500")
ventana.configure(bg="#e6f7ff")  # Fondo celeste claro

# Título de la ventana
titulo = tk.Label(ventana, text="🤖 TuriBot - Asistente de Viajes", font=("Arial", 16, "bold"), bg="#e6f7ff")
titulo.pack(pady=10)

# Área de texto para historial de conversación
historial = scrolledtext.ScrolledText(ventana, wrap=tk.WORD, width=70, height=15, bg="white", fg="black", font=("Arial", 10))
historial.pack(padx=10, pady=10)
historial.config(state=tk.NORMAL)
historial.insert(tk.END, "🤖 TuriBot: ¡Hola! Soy tu asistente de viajes. ¿En qué puedo ayudarte?\n")
historial.insert(tk.END, "Selecciona una pregunta del menú o escribe tu propia consulta.\n")
historial.config(state=tk.DISABLED)

# Menú de opciones dentro de la conversación
menu_preguntas = [
    "¿Qué regiones de Hidalgo puedo visitar?",
    "¿Cuáles son los tipos de lugar que puedo visitar?",
    "¿Qué tipo de espacio se pueden visitar?",
    "¿Qué tipo de itinerario puedo realizar en mi viaje?",
    "¿Durante qué temporada del año puedo viajar?",
    "¿Durante qué horario se puede salir?",
    "¿Con qué presupuesto puedo hacer mi viaje?"
]


def mostrar_menu():
    historial.config(state=tk.NORMAL)
    historial.insert(tk.END, "\n📌 Opciones de preguntas:\n", "bot")
    for pregunta in menu_preguntas:
        historial.insert(tk.END, f"➡️ {pregunta}\n", "bot")
    historial.config(state=tk.DISABLED)


mostrar_menu()


# Función para obtener respuesta del chatbot
# Función para obtener respuesta del chatbot
def obtener_respuesta():
    pregunta = entrada_usuario.get()  # Asegúrate de obtener la entrada del usuario

    historial.config(state=tk.NORMAL)
    historial.insert(tk.END, "\n🟢 Tú: " + pregunta + "\n", "user")

    # Lista de frases de despedida
    despedidas = ["adiós", "adios", "hasta luego", "nos vemos", "chau", "hasta pronto", "hasta la próxima"]

    # Verificamos si la pregunta contiene alguna de las despedidas
    if any(despedida in pregunta.lower() for despedida in despedidas):
        historial.insert(tk.END, "\n🔴 TuriBot: ¡Hasta pronto! Cerrando el chat...\n", "bot")
        historial.config(state=tk.DISABLED)
        ventana.after(2000, ventana.destroy)  # Cierra en 2 segundos
    else:
        respuesta = chatbot.get_response(pregunta)

        # Si el chatbot no tiene una respuesta entrenada
        if float(respuesta.confidence) < 0.5:
            respuesta = "Aún no he aprendido eso. Pregunta algo más sobre Hidalgo. 😊"

        historial.insert(tk.END, "\n🤖 TuriBot: " + str(respuesta) + "\n", "bot")

    historial.config(state=tk.DISABLED)
    historial.yview(tk.END)

    entrada_usuario.delete(0, tk.END)


# Caja de entrada de usuario
entrada_usuario = tk.Entry(ventana, width=50, font=("Arial", 12))
entrada_usuario.pack(padx=10, pady=10)

# Botón para enviar mensaje
boton_enviar = tk.Button(ventana, text="Enviar", command=obtener_respuesta, bg="#007BFF", fg="white",
                         font=("Arial", 12, "bold"))
boton_enviar.pack(pady=5)

# Ejecutar la ventana
ventana.mainloop()