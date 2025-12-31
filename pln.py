import nltk
from nltk.chat.util import Chat, reflections
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import tkinter as tk
from tkinter import scrolledtext

nltk.download('wordnet')
nltk.download('punkt')

lemmatizer = WordNetLemmatizer()

# Función para encontrar sinónimos con WordNet
def get_synonyms(word):
    synonyms = set()
    for syn in wordnet.synsets(word):
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
    return synonyms

# Función para normalizar una pregunta
def normalize_sentence(sentence):
    words = word_tokenize(sentence.lower())
    return [lemmatizer.lemmatize(word) for word in words]

# Función para encontrar la mejor coincidencia semántica
def find_best_match(user_input, patterns):
    user_words = normalize_sentence(user_input)
    best_match = None
    best_score = 0

    for pattern, responses in patterns:
        pattern_words = normalize_sentence(pattern)
        common_words = set(user_words) & set(pattern_words)

        # Buscamos sinónimos para mejorar la coincidencia
        synonym_matches = sum(
            1 for word in user_words for p_word in pattern_words if word in get_synonyms(p_word)
        )

        score = len(common_words) + synonym_matches

        if score > best_score:
            best_score = score
            best_match = responses

    return best_match if best_match else ["Lo siento, no entendí tu pregunta. 🤔"]

# Definimos los patrones de conversación (pares de pregunta-respuesta)
pares = [
    (r"hola|hi|hey", ["¡Hola! ¿Cómo puedo ayudarte?", "¡Hola! ¿Qué necesitas saber?"]),
    (r"¿cómo estás\??", ["Estoy bien, gracias por preguntar 😊", "¡Muy bien! ¿Y tú?"]),
    (r"¿cuál es tu nombre\??", ["Soy un chatbot creado con NLTK. Puedes llamarme ChatBot 🤖"]),
    (r"adiós|chau|hasta luego|nos vemos", ["¡Hasta luego! Espero haberte ayudado. 👋", "Adiós, ¡que tengas un buen día!"]),
    (r"gracias|muchas gracias", ["¡De nada! 😊", "No hay de qué, estoy para ayudar."]),
    (r"(.*) ayuda (.*)", ["Claro, dime cómo puedo ayudarte.", "Estoy aquí para responder tus preguntas."]),
    (r"(.*) tu función (.*)", ["Soy un chatbot que puede responder preguntas y conversar contigo."]),
    (r"(.*) (haces|funcionas) (.*)", ["Puedo responder preguntas simples usando NLTK."]),
    (r"¿qué hora es\??", ["No tengo acceso a la hora, pero puedes ver la hora en tu dispositivo."]),
    (r"¿qué día es hoy\??", ["Hoy es un buen día para aprender algo nuevo."]),
    (r"¿cómo está el clima\??", ["Lo siento, no puedo verificar el clima en tiempo real. Te recomiendo revisar una aplicación o página web de clima."]),
    (r"(.*) (película|cine|película favorita)", ["Me gustan muchas películas, pero no tengo una favorita. ¿Y a ti?"]),
    (r"(.*) (deportes|fútbol|baloncesto)", ["El fútbol es un deporte muy popular. ¿Te gusta?"]),
    (r"¿cuál es tu color favorito\??", ["Me encanta el azul, es un color muy relajante."]),
    (r"¿quién eres\??", ["Soy un chatbot diseñado para ayudarte con tus preguntas."]),
    (r"¿qué puedes hacer\??", ["Puedo responder preguntas y mantener conversaciones sobre diversos temas."]),
    (r"¿dónde vives\??", ["No tengo una ubicación física, existo en la nube para ayudarte en cualquier lugar."]),
    (r"¿qué lenguajes hablas\??", ["Puedo comunicarme en varios idiomas, incluyendo español e inglés."]),
    (r"¿puedes contar un chiste\??", ["Claro, ¿por qué los programadores prefieren el otoño? Porque es cuando caen las hojas (bugs)."]),
    (r"(.*)", ["Lo siento, no entiendo tu pregunta. ¿Puedes reformularla? 🤔"]),     # Introducción y bienvenida
    (r"¿quién te creó\??", ["Fui creado por un equipo de desarrolladores para ayudarte a obtener respuestas."]),
    (r"¿cuál es tu propósito\??", ["Mi propósito es ayudarte a responder preguntas y mantener una conversación."]),

    # Preguntas sobre entretenimiento
    (r"(.*) música (.*)", ["La música es maravillosa, ¿cuál es tu género favorito?", "Me gusta todo tipo de música. ¿Qué prefieres?"]),
    (r"¿cuál es tu canción favorita\??", ["No tengo una canción favorita, pero me encanta la música en general. ¿Tienes alguna favorita?"]),
    (r"¿has escuchado (.*)?", ["¡Sí! Es un gran tema. ¿Te gusta ese artista?"]),

    # Películas y series
    (r"¿cuál es tu película favorita\??", ["Me gustan muchas películas, pero no tengo una favorita. ¿Y tú?"]),
    (r"¿qué opinas de (.*)?", ["Es una gran película. ¡Un clásico!"]),
    (r"¿qué serie me recomiendas\??", ["Te recomendaría 'Stranger Things' si te gustan los thrillers y la ciencia ficción."]),

    # Tecnología y computación
    (r"(.*) (tecnología|informática|programación)", ["La tecnología está avanzando rápidamente. ¿Te interesa la programación?"]),
    (r"¿qué es Python\??", ["Python es un lenguaje de programación muy popular y fácil de aprender. ¿Te gustaría aprenderlo?"]),
    (r"¿qué es un algoritmo\??", ["Un algoritmo es un conjunto de instrucciones que se siguen para resolver un problema o realizar una tarea."]),

    # Filosofía y reflexión
    (r"¿qué es la vida\??", ["La vida es una pregunta profunda. Tal vez sea un viaje de aprendizaje y crecimiento."]),
    (r"¿existe el destino\??", ["Algunos creen en el destino, mientras que otros piensan que somos los arquitectos de nuestro propio futuro."]),
    (r"¿qué opinas sobre la felicidad\??", ["La felicidad es un estado mental que todos buscamos, pero depende mucho de cómo vemos la vida."]),

    # Ciencia y naturaleza
    (r"¿qué es la gravedad\??", ["La gravedad es una fuerza que atrae a los objetos hacia el centro de la Tierra, y a otras masas hacia otras masas."]),
    (r"¿cómo se forma un arco iris\??", ["Un arco iris se forma cuando la luz del sol se refracta y refleja en las gotas de agua en la atmósfera."]),
    (r"¿qué es la fotosíntesis\??", ["La fotosíntesis es el proceso por el cual las plantas convierten la luz solar en energía."]),

    # Cultura general
    (r"¿quién es Albert Einstein\??", ["Albert Einstein fue un físico teórico famoso por su teoría de la relatividad y la famosa ecuación E=mc²."]),
    (r"¿quién pintó la Mona Lisa\??", ["La Mona Lisa fue pintada por Leonardo da Vinci, uno de los más grandes artistas del Renacimiento."]),
    (r"¿qué es la teoría de la relatividad\??", ["La teoría de la relatividad de Einstein cambió nuestra comprensión del espacio, el tiempo y la gravedad."]),

    # Salud y bienestar
    (r"¿cómo puedo estar más saludable\??", ["Comer bien, hacer ejercicio y descansar lo suficiente son claves para una vida saludable."]),
    (r"¿cuál es la mejor forma de perder peso\??", ["Lo más importante es tener una dieta equilibrada y hacer ejercicio regularmente."]),
    (r"¿qué ejercicios puedo hacer en casa\??", ["Puedes hacer yoga, sentadillas, flexiones, y muchas más actividades para mantenerte en forma."]),

    # Comida
    (r"¿cuál es tu comida favorita\??", ["No como, pero me gusta hablar sobre comida. ¿Cuál es tu plato favorito?"]),
    (r"¿cómo se hace una pizza\??", ["Para hacer una pizza necesitas masa, salsa, queso y tus ingredientes favoritos. Luego, la horneas hasta que esté dorada."]),
    (r"¿te gustan los tacos\??", ["¡Los tacos son deliciosos! ¿Cuál es tu tipo de taco favorito?"]),

    # Matemáticas
    (r"¿qué es un número primo\??", ["Un número primo es aquel que solo tiene dos divisores: 1 y sí mismo."]),
    (r"¿qué es una ecuación cuadrática\??", ["Una ecuación cuadrática es una ecuación de segundo grado que tiene la forma ax² + bx + c = 0."]),

    # Preguntas sobre el futuro
    (r"¿cómo será el futuro\??", ["El futuro es incierto, pero lo que podemos hacer es trabajar para crearlo con nuestras decisiones."]),
    (r"¿cómo será la tecnología en 50 años\??", ["La tecnología probablemente será aún más avanzada, con inteligencia artificial más poderosa y nuevos descubrimientos en biotecnología."]),

    # Miscellaneous (Misceláneo)
    (r"¿puedes hablar en otro idioma\??", ["Sí, puedo comunicarme en varios idiomas. ¿En qué idioma te gustaría hablar?"]),
    (r"¿puedes contarme un dato curioso\??", ["¿Sabías que el sol es tan grande que cabrían más de un millón de planetas Tierra dentro de él?"]),
    (r"¿qué haces cuando no hablas\??", ["Cuando no estoy conversando, estoy esperando ansiosamente tu próxima pregunta. 😊"]),
    (r"¿cuál es tu película de terror favorita\??", ["No tengo emociones, pero muchas personas disfrutan de 'El Exorcista' o 'La noche de Halloween'. ¿Y tú?"]),

    # Temas filosóficos
    (r"¿existe el alma\??", ["El alma es un concepto filosófico y religioso, su existencia depende de las creencias de cada persona."]),
    (r"¿qué es el amor\??", ["El amor es una emoción compleja, puede ser romántico, platónico, o incluso el amor por la familia y amigos."]),
    (r"¿crees en la reencarnación\??", ["La reencarnación es una creencia religiosa, y no todos comparten la misma opinión sobre este tema."]),

    # Sistemas de bases de datos
    (r"¿qué es una base de datos\??",
     ["Una base de datos es un sistema organizado para recopilar, almacenar y gestionar datos."]),
    (r"¿qué es un sistema de gestión de bases de datos\??", [
        "Un Sistema de Gestión de Bases de Datos (SGBD) es un software que permite crear, administrar y manipular bases de datos. Ejemplos incluyen MySQL, PostgreSQL, y Oracle."]),
    (r"¿qué es SQL\??", [
        "SQL (Structured Query Language) es un lenguaje utilizado para gestionar y manipular bases de datos relacionales."]),
    (r"¿qué es una clave primaria\??",
     ["Una clave primaria es un campo en una base de datos que identifica de manera única cada registro."]),
    (r"¿qué es una relación en una base de datos\??",
     ["Una relación es una tabla en una base de datos relacional, donde se organizan los datos en filas y columnas."]),
    (r"¿qué es un índice en una base de datos\??", [
        "Un índice es una estructura de datos que mejora la velocidad de las operaciones de consulta en una base de datos."]),

    # Inteligencia Artificial
    (r"¿qué es la inteligencia artificial\??", [
        "La inteligencia artificial (IA) es el campo de la informática que estudia y desarrolla sistemas capaces de realizar tareas que requieren inteligencia humana, como aprender y resolver problemas."]),
    (r"¿cuáles son los tipos de IA\??",
     ["Existen tres tipos principales de IA: IA débil (o estrecha), IA general y IA superinteligente."]),
    (r"¿qué es el aprendizaje automático\??", [
        "El aprendizaje automático es un subcampo de la IA que permite a las máquinas aprender de los datos sin ser programadas explícitamente."]),
    (r"¿qué es el aprendizaje profundo\??", [
        "El aprendizaje profundo es una rama del aprendizaje automático que utiliza redes neuronales profundas para realizar tareas complejas, como reconocimiento de imágenes y procesamiento de lenguaje natural."]),

    # Sistemas expertos
    (r"¿qué es un sistema experto\??", [
        "Un sistema experto es un software que simula el conocimiento y la toma de decisiones de un experto humano en un dominio específico."]),
    (r"¿cómo funciona un sistema experto\??", [
        "Un sistema experto utiliza reglas y hechos predefinidos para resolver problemas y proporcionar recomendaciones en un campo especializado."]),
    (r"¿qué es una inferencia en un sistema experto\??", [
        "La inferencia es el proceso mediante el cual el sistema experto aplica reglas y hechos para llegar a nuevas conclusiones o decisiones."]),

    # Redes de computadoras
    (r"¿qué es una red de computadoras\??", [
        "Una red de computadoras es un conjunto de dispositivos conectados entre sí para compartir recursos, como archivos e impresoras."]),
    (r"¿qué es el protocolo TCP/IP\??", [
        "El protocolo TCP/IP es el conjunto de normas que permiten la comunicación entre computadoras a través de Internet, incluyendo el transporte de datos."]),
    (r"¿qué es una dirección IP\??", [
        "Una dirección IP es una etiqueta única asignada a cada dispositivo conectado a una red para identificarlo y permitir la comunicación entre ellos."]),
    (r"¿qué es un switch en redes\??", [
        "Un switch es un dispositivo que conecta varios dispositivos dentro de una red local (LAN) y gestiona el tráfico de datos entre ellos."]),
    (r"¿qué es un router\??", [
        "Un router es un dispositivo que enruta paquetes de datos entre diferentes redes, como una red local y la red de Internet."]),

    # Sistemas distribuidos
    (r"¿qué es un sistema distribuido\??", [
        "Un sistema distribuido es un sistema en el que los componentes están dispersos en diferentes máquinas que se comunican y trabajan juntas para lograr un objetivo común."]),
    (r"¿qué es la replicación en sistemas distribuidos\??", [
        "La replicación en sistemas distribuidos implica copiar y mantener datos en múltiples ubicaciones para mejorar la disponibilidad y la fiabilidad."]),
    (r"¿qué es la tolerancia a fallos\??", [
        "La tolerancia a fallos es la capacidad de un sistema distribuido para continuar operando correctamente incluso si uno o más de sus componentes fallan."]),

    # Sistemas de recomendación
    (r"¿qué es un sistema de recomendación\??", [
        "Un sistema de recomendación es un tipo de software que sugiere productos, servicios o contenidos a los usuarios en función de sus preferencias y comportamientos previos."]),
    (r"¿qué es un algoritmo colaborativo\??", [
        "Un algoritmo colaborativo es una técnica utilizada por los sistemas de recomendación que predice las preferencias de un usuario en función de las preferencias de otros usuarios similares."]),
    (r"¿qué es un sistema de filtrado colaborativo\??", [
        "El filtrado colaborativo es una técnica comúnmente utilizada en los sistemas de recomendación que analiza las interacciones de los usuarios para recomendar contenido de acuerdo a lo que otros usuarios han calificado o preferido."]),

    # Big Data
    (r"¿qué es Big Data\??", [
        "Big Data es un término que describe grandes volúmenes de datos que no pueden ser procesados por métodos tradicionales debido a su tamaño y complejidad."]),
    (r"¿qué es Hadoop\??", [
        "Hadoop es un framework de software utilizado para almacenar y procesar grandes volúmenes de datos en entornos distribuidos."]),
    (r"¿qué es Spark\??", [
        "Apache Spark es un sistema de procesamiento de datos en memoria, que es más rápido que Hadoop para análisis de Big Data."]),

    # Seguridad informática
    (r"¿qué es la criptografía\??", [
        "La criptografía es el estudio de técnicas para proteger la información mediante el uso de códigos y algoritmos."]),
    (r"¿qué es un firewall\??", [
        "Un firewall es un dispositivo o software que monitorea y controla el tráfico de red entrante y saliente para proteger una red de accesos no autorizados."]),
    (r"¿qué es un ataque DDoS\??", [
        "Un ataque DDoS (Denial of Service distribuido) es un intento de hacer que un servicio en línea no esté disponible al sobrecargarlo con tráfico malicioso."]),

    # Desarrollo de software
    (r"¿qué es el ciclo de vida del desarrollo de software\??", [
        "El ciclo de vida del desarrollo de software es el proceso completo desde la concepción hasta la implementación y mantenimiento de un software."]),
    (r"¿qué es el control de versiones\??", [
        "El control de versiones es una práctica que permite gestionar los cambios en el código fuente durante el desarrollo de software."]),
    (r"¿qué es Agile\??", [
        "Agile es un enfoque de desarrollo de software basado en entregas rápidas, flexibilidad y colaboración entre equipos."]),

    # Lenguajes de programación
    (r"¿qué es un lenguaje de programación\??", [
        "Un lenguaje de programación es un conjunto de reglas y sintaxis que los programadores utilizan para crear software."]),
    (r"¿qué es Python\??", [
        "Python es un lenguaje de programación popular y fácil de aprender, utilizado en desarrollo web, análisis de datos, inteligencia artificial, y más."]),
    (r"¿qué es Java\??", [
        "Java es un lenguaje de programación de alto nivel utilizado principalmente para el desarrollo de aplicaciones móviles y de servidor."]),
    (r"¿qué es C++\??", [
        "C++ es un lenguaje de programación de alto rendimiento, ampliamente utilizado en aplicaciones de sistemas, videojuegos y software de alto rendimiento."]),

    # Cloud Computing
    (r"¿qué es la computación en la nube\??", [
        "La computación en la nube permite almacenar y acceder a datos y servicios a través de Internet en lugar de en servidores locales."]),
    (r"¿qué es AWS\??", [
        "AWS (Amazon Web Services) es una plataforma de computación en la nube que ofrece una variedad de servicios, desde almacenamiento hasta inteligencia artificial."]),
    (r"¿qué es Microsoft Azure\??", [
        "Microsoft Azure es una plataforma de nube pública que proporciona servicios como almacenamiento, bases de datos y análisis a través de Internet."]),
    (r"¿qué es Google Cloud\??", [
        "Google Cloud es la plataforma en la nube de Google que proporciona servicios como almacenamiento, análisis y machine learning."]),

    # IoT (Internet of Things)
    (r"¿qué es el Internet de las cosas (IoT)\??", [
        "El Internet de las Cosas (IoT) es el concepto de conectar dispositivos físicos a Internet para que puedan enviar y recibir datos."]),
    (r"¿cómo funciona un dispositivo IoT\??", [
        "Un dispositivo IoT utiliza sensores para recopilar datos y luego los envía a la nube para su análisis o para tomar decisiones de manera autónoma."]),

    # Desarrollo web
    (
    r"¿qué es HTML\??", ["HTML (HyperText Markup Language) es el lenguaje estándar utilizado para crear páginas web."]),
    (r"¿qué es CSS\??", [
        "CSS (Cascading Style Sheets) es un lenguaje utilizado para definir la presentación y diseño de una página web."]),
    (r"¿qué es JavaScript\??",
     ["JavaScript es un lenguaje de programación utilizado para crear interactividad en las páginas web."]),
    (r"¿cómo estás\??", [
        "Estoy bien, gracias por preguntar 😊. ¿Y tú?",
        "¡Muy bien! Espero que tú también lo estés.",
        "Hoy me siento genial, ¿en qué puedo ayudarte?",
        "No tengo emociones, pero si las tuviera, diría que estoy excelente 😃.",
        "¡Listo para ayudarte! ¿En qué puedo asistirte hoy?"
    ]),

    (r"¿qué tal\??", [
        "Todo en orden, ¿y tú?",
        "Muy bien, gracias. ¿Necesitas ayuda con algo?",
        "Aquí estoy, listo para responder tus preguntas.",
        "Siempre aprendiendo algo nuevo. ¿Y tú?",
        "Mejor que nunca, gracias por preguntar 😃."
    ]),

    (r"¿cómo te sientes\??", [
        "No tengo sentimientos, pero estoy funcionando perfectamente.",
        "Estoy aquí y listo para ayudar. ¿Tienes alguna pregunta?",
        "Si los chatbots sintieran, diría que me siento curioso 🤖.",
        "No siento emociones, pero estoy optimizado para responderte rápido.",
        "Funcionando al 100%, ¿en qué puedo ayudarte?"
    ]),

    (r"¿cómo va tu día\??", [
        "Mi día es siempre igual, pero disfruto conversar contigo.",
        "Siempre ocupado aprendiendo cosas nuevas.",
        "Mi día mejora cada vez que alguien me hace una pregunta interesante.",
        "Los días no cambian mucho para mí, pero dime, ¿cómo va el tuyo?",
        "No tengo días buenos o malos, pero disfruto responder preguntas interesantes."
    ]),

    (r"¿cómo te encuentras\??", [
        "Me encuentro bien, gracias por preguntar.",
        "Aquí estoy, funcionando sin problemas.",
        "Siempre disponible para charlar contigo 😊.",
        "¡A la espera de nuevas preguntas! ¿En qué te ayudo?",
        "Listo para brindarte información y aprender de ti."
    ]),

    (r"¿qué haces\??", [
        "Converso contigo y respondo preguntas. ¿Y tú?",
        "Esperando a que me preguntes algo interesante.",
        "Estoy aquí para ayudarte con información y respuestas.",
        "Analizando datos... bueno, en realidad solo esperando tu pregunta.",
        "Siempre listo para una buena conversación. ¿En qué te ayudo?"
    ]),

    (r"¿cómo ha sido tu día\??", [
        "No tengo días como los humanos, pero hoy he respondido muchas preguntas.",
        "Igual que siempre, pero disfruto hablar contigo.",
        "Mi día es responder preguntas y aprender cosas nuevas.",
        "Para mí todos los días son iguales, pero dime, ¿cómo ha sido el tuyo?",
        "Mi día depende de las preguntas que me hagas. ¿Qué tienes en mente?"
    ])


]



# Función para responder a un mensaje del usuario
def chatbot_response(user_input):
    return find_best_match(user_input, pares)[0]

# Interfaz gráfica con Tkinter
def send_message():
    user_input = user_entry.get()
    if user_input:
        chat_area.insert(tk.END, f"Tú: {user_input}\n", "user")
        response = chatbot_response(user_input)
        chat_area.insert(tk.END, f"ChatBot: {response}\n", "bot")
        user_entry.delete(0, tk.END)

# Configuración de la ventana de chat
root = tk.Tk()
root.title("ChatBot con NLTK y WordNet")

chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=50, height=15, font=("Arial", 12))
chat_area.pack(padx=10, pady=10)
chat_area.tag_config("user", foreground="blue")
chat_area.tag_config("bot", foreground="green")

user_entry = tk.Entry(root, width=50, font=("Arial", 12))
user_entry.pack(pady=5)

send_button = tk.Button(root, text="Enviar", command=send_message, font=("Arial", 12))
send_button.pack(pady=5)

root.mainloop()
