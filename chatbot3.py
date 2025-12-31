import nltk
import string
import unidecode
import random
from nltk.stem import SnowballStemmer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import tkinter as tk
from tkinter import scrolledtext, font as tkfont
from PIL import ImageTk, Image, ImageSequence
import os

nltk.download('punkt')
nltk.download('stopwords')

# Inicializar herramientas de NLP
stemmer = SnowballStemmer('spanish')
stop_words = set(stopwords.words('spanish') + ['?', '¿', '!', '¡'])


class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chatbot de Turismo en Hidalgo")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        self.root.configure(bg='#f0f0f0')

        # Cargar icono
        try:
            self.root.iconbitmap('hidalgo.ico')
        except:
            pass

        # Configurar estilo
        self.chat_font = tkfont.Font(family="Helvetica", size=12)
        self.button_font = tkfont.Font(family="Helvetica", size=10, weight="bold")

        # Crear marco principal
        self.main_frame = tk.Frame(root, bg='#f0f0f0')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Crear marco para el GIF
        self.gif_frame = tk.Frame(self.main_frame, bg="#f0f0f0", width=20, height=15)
        self.gif_frame.pack(fill=tk.X, pady=(0, 10))

        # Mostrar GIF animado
        self.gif_path = r"C:\Users\Josue\Downloads\7e833b7519d6ab4ccc497384345e3134_w200.gif"
        try:
            self.robot_gif = Image.open(self.gif_path)

            self.frames = [ImageTk.PhotoImage(frame) for frame in ImageSequence.Iterator(self.robot_gif)]
            self.frame_index = 0
            self.gif_label = tk.Label(self.gif_frame, bg="#f0f0f0")
            self.gif_label.pack(pady=(0, 10))
            self.animate_gif()
        except Exception as e:
            print(f"Error loading GIF: {e}")


        # Crear área de chat
        self.chat_area = scrolledtext.ScrolledText(
            self.main_frame,
            wrap=tk.WORD,
            width=60,
            height=20,
            font=self.chat_font,
            bg='white',
            fg='#333333'
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        self.chat_area.config(state=tk.DISABLED)

        # Configurar etiquetas para el chat
        self.chat_area.tag_configure("user", foreground="#2c3e50")
        self.chat_area.tag_configure("bot", foreground="#16a085")
        self.chat_area.tag_configure("bold", font=("Helvetica", 12, "bold"))

        # Crear marco de entrada
        self.input_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        self.input_frame.pack(fill=tk.X, pady=(0, 10))

        # Campo de entrada de texto
        self.user_input = tk.Entry(
            self.input_frame,
            font=self.chat_font,
            bg='white',
            fg='#333333',
            relief=tk.FLAT
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind("<Return>", self.send_message)

        # Botón de enviar
        self.send_button = tk.Button(
            self.input_frame,
            text="Enviar",
            font=self.button_font,
            bg='#4CAF50',
            fg='white',
            activebackground='#45a049',
            command=self.send_message,
            relief=tk.FLAT
        )
        self.send_button.pack(side=tk.RIGHT)

        # Botón de sugerencias
        self.suggestions_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        self.suggestions_frame.pack(fill=tk.X)

        self.suggestion_label = tk.Label(
            self.suggestions_frame,
            text="Preguntas sugeridas:",
            font=self.button_font,
            bg='#f0f0f0',
            fg='#333333'
        )
        self.suggestion_label.pack(anchor=tk.W)

        self.suggestions_buttons = []
        suggestions = [
            "¿Qué pueblos mágicos hay?",
            "Recomiéndame comida típica",
            "¿Que tipos de artesanias hay?"
        ]

        for i, suggestion in enumerate(suggestions):
            btn = tk.Button(
                self.suggestions_frame,
                text=suggestion,
                font=self.chat_font,
                bg='#e7e7e7',
                fg='#333333',
                relief=tk.FLAT,
                command=lambda s=suggestion: self.insert_suggestion(s)
            )
            btn.pack(side=tk.LEFT, padx=(0, 10))
            self.suggestions_buttons.append(btn)

        # Mostrar mensaje de bienvenida
        self.display_message("Chatbot", "¡Hola! Soy tu guía de turismo en Hidalgo. ¿En qué puedo ayudarte hoy?")

    def animate_gif(self):
        """Animate the GIF by cycling through frames"""
        self.frame_index = (self.frame_index + 1) % len(self.frames)
        self.gif_label.config(image=self.frames[self.frame_index])
        self.root.after(100, self.animate_gif)

    def insert_suggestion(self, text):
        self.user_input.delete(0, tk.END)
        self.user_input.insert(0, text)
        self.user_input.focus()

    def send_message(self, event=None):
        user_message = self.user_input.get()
        if user_message.strip() == "":
            return

        self.display_message("Tú", user_message)
        self.user_input.delete(0, tk.END)

        # Procesar el mensaje
        intencion = detectar_intencion(user_message)
        bot_response = generar_respuesta(intencion)
        self.display_message("Chatbot", bot_response)

    def display_message(self, sender, message):
        self.chat_area.config(state=tk.NORMAL)

        if sender == "Chatbot":
            tag = "bot"
            self.chat_area.insert(tk.END, f"Chatbot: ", ("bold", tag))
        else:
            tag = "user"
            self.chat_area.insert(tk.END, f"Tú: ", ("bold", tag))

        self.chat_area.insert(tk.END, f"{message}\n\n", tag)
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)

# Intenciones específicas de turismo en Hidalgo
intents = {
    "saludo": ["hola", "buenos dias", "buenas tardes", "hey", "saludos"],
    "como_estas": ["como estas", "que tal estas", "como va tu dia", "que tal va tu dia"],
    "despedida": ["adios", "hasta luego", "nos vemos", "bye", "chao"],
    "pueblos_magicos": ["pueblos magicos", "pueblo magico", "que pueblos magicos hay", "recomienda pueblos magicos"],
    "gastronomia": ["comida tipica", "platillos tradicionales", "que comer", "barbacoa", "pastes", "mixiotes","gastronomia"],
    "balnearios": ["balnearios", "aguas termales", "donde bañarse", "grutas tolantongo", "parques acuaticos"],
    "zonas_arqueologicas": ["zonas arqueologicas", "piramides", "tula", "atlantes", "sitios prehispanicos"],
    "ecoturismo": ["ecoturismo", "senderismo", "donde caminar", "parque nacional", "el chico", "aventura"],
    "festivales": ["festivales", "ferias", "eventos culturales", "fiesta del paste", "feria san francisco"],
    "museos": ["museos", "museo de mineria", "museo rehilete", "museo fotografia", "centros culturales"],
    "clima": ["clima", "tiempo", "cuando viajar", "mejor epoca", "temperatura"],
    "transporte": ["como llegar", "transporte", "autobuses", "como moverme", "renta de autos"],
    "hospedaje": ["hoteles", "donde hospedarse", "hospedaje", "cabinas", "airbnb"],
    "artesanias": ["artesanias", "productos tipicos", "souvenirs", "tenangos", "bordados"],
    "itinerarios": ["itinerario", "ruta turistica", "que hacer en 3 dias", "plan de viaje"],
    "historia": ["historia de hidalgo", "origen", "antecedentes", "cultura otomi", "herencia minera"],
    "fotografia": ["lugares para fotos", "fotos instagram", "vistas panoramicas", "paisajes", "fotografia"],
    "viaje_familiar": ["viaje con niños", "actividades familiares", "lugares para niños", "parques infantiles"],
    "viaje_romantico": ["lugares romanticos", "escapada en pareja", "hoteles boutique", "cenas romanticas"],
    "viaje_aventura": ["deportes extremos", "rapel", "tirolinas", "cañonismo", "bicicleta de montaña"],
    "presupuesto": ["presupuesto", "costos", "cuanto cuesta", "viaje economico", "gastos aproximados"],
    "seguridad": ["es seguro", "recomendaciones seguridad", "zonas peligrosas", "que evitar"],
    "tours": ["tours", "excursiones", "guias turisticos", "paquetes turisticos", "visitas guiadas"],
    "temporada_alta": ["temporada alta", "cuando hay mas gente", "fechas concurridas", "evitar multitudes"],
    "temporada_baja": ["temporada baja", "cuando hay menos gente", "precios bajos", "ventajas temporada baja"],
    "lugares_ocultos": ["lugares poco conocidos", "secretos", "joyas escondidas", "fuera del turismo tipico"],
    "compras": ["donde comprar", "mercados", "tiendas", "centros comerciales", "plazas"],
    "vida_nocturna": ["noche", "bares", "antros", "vida nocturna", "donde salir de noche"],
    "flora_fauna": ["naturaleza", "animales", "plantas", "aves", "observacion fauna"],
    "patrimonio": ["patrimonio cultural", "unesco", "sitios importantes", "monumentos historicos"],
    "religion": ["iglesias", "templos", "turismo religioso", "peregrinaciones", "festividades religiosas"],
    "cultura_viva": ["comunidades indigenas", "tradiciones", "costumbres", "fiestas populares"],
    "cafe": ["cafetaleros", "cafe de altura", "tours de cafe", "fincas cafetaleras"],
    "pulque": ["pulque", "haciendas pulqueras", "bebidas tradicionales", "curados"],
    "vinos": ["vinos", "viñedos", "tour del vino", "cata de vinos"],
    "cerveza": ["cerveza artesanal", "microcervecerias", "tours cerveceros", "festivales cerveza"],
    "quesos": ["quesos", "productos lacteos", "queseria", "quesos artesanales"],
    "dulces": ["dulces tipicos", "ates", "alfajores", "postres tradicionales"],
    "vegetariano": ["opciones vegetarianas", "comida vegana", "restaurantes saludables"],
    "accesibilidad": ["accesibilidad", "sillas de ruedas", "movilidad reducida", "lugares accesibles"],
    "mascotas": ["viajar con mascotas", "hoteles pet friendly", "parques para perros"],
    "lluvias": ["que hacer si llueve", "actividades bajo techo", "museos para dias lluviosos"],
    "frio": ["que hacer en invierno", "ropa para clima frio", "lugares con nieve"],
    "calor": ["que hacer en verano", "como refrescarse", "lugares con albercas"],
    "fotografia_nocturna": ["fotos de noche", "lugares para fotografia nocturna", "astrofotografia"],
    "estrellas": ["observacion estrellas", "astronomia", "mejores lugares para ver estrellas"],
    "senderos": ["senderos", "rutas para caminar", "caminatas", "recorridos peatonales"],
    "cascadas": ["cascadas", "saltos de agua", "donde ver cascadas", "cataratas"],
    "grutas": ["grutas", "cuevas", "exploracion", "espeleologia"],
    "miradores": ["miradores", "vistas panoramicas", "atardeceres", "vistas espectaculares"],
    "flores": ["jardines", "flores", "floracion", "tulipanes", "orquideas"],
    "mariposas": ["mariposarios", "observacion mariposas", "santuarios mariposas"],
    "aves": ["observacion aves", "birdwatching", "aves endemicas", "santuarios aves"],
    "caballos": ["paseos a caballo", "equitacion", "ranchos", "haciendas ganaderas"],
    "bicicleta": ["rutas para bicicleta", "cicloturismo", "alquiler bicicletas"],
    "moto": ["rutas para moto", "motociclismo", "carreteras panoramicas"],
    "auto": ["rutas escenicas", "road trip", "viaje en auto", "carreteras"],
    "tren": ["tren turistico", "viaje en tren", "trenes historicos"],
    "teleferico": ["telefericos", "gondolas", "vistas aereas"],
    "globo": ["vuelo en globo", "globo aerostatico", "paseos en globo"],
    "parapente": ["parapente", "ala delta", "deportes aereos"],
    "pesca": ["pesca deportiva", "lugares para pescar", "rios para pesca"],
    "camping": ["camping", "zonas para acampar", "campamentos"],
    "cabana": ["cabañas", "alojamiento rustico", "hospedaje en bosque"],
    "lujo": ["hoteles de lujo", "resorts", "experiencias premium"],
    "economico": ["alojamiento economico", "viaje low cost", "presupuesto ajustado"],
    "sostenible": ["turismo sostenible", "ecoalojamientos", "viaje responsable"],
    "hidalgo": ["háblame de Hidalgo", "información sobre Hidalgo", "qué debo saber sobre Hidalgo"],
    "la_huasteca": ["qué es La Huasteca", "dónde está La Huasteca", "información sobre La Huasteca"],
    "sierra_alta": ["qué es la Sierra Alta", "información sobre la Sierra Alta", "dónde está la Sierra Alta"],
    "sierra_baja": ["qué es la Sierra Baja", "información sobre la Sierra Baja", "dónde se encuentra la Sierra Baja"],
    "sierra_gorda": ["qué es la Sierra Gorda", "información sobre la Sierra Gorda", "dónde está la Sierra Gorda"],
    "sierra_oriental": ["qué es la Sierra Oriental", "información sobre la Sierra Oriental", "dónde se encuentra la Sierra Oriental"],
    "valle_de_tulancingo": ["qué es el Valle de Tulancingo", "información sobre el Valle de Tulancingo", "dónde está el Valle de Tulancingo"],
    "cuenca_minera": ["qué es la Cuenca Minera", "información sobre la Cuenca Minera", "dónde está la Cuenca Minera"],
    "altiplano_pulquero": ["qué es el Altiplano Pulquero", "información sobre el Altiplano Pulquero", "dónde se encuentra el Altiplano Pulquero"],
    "cuenca_de_mexico": ["qué es la Cuenca de México", "información sobre la Cuenca de México", "dónde está la Cuenca de México"],
    "el_mezquital": ["qué es El Mezquital", "información sobre El Mezquital", "dónde está El Mezquital"],
    "quiero_viajar": ["quiero viajar", "dónde puedo viajar", "me gustaría viajar", "sugerencias para viajar", "recomiéndame un destino"],
    "mejor_epoca_para_viajar": ["cuál es la mejor época para viajar a Hidalgo", "cuándo es el mejor momento para visitar Hidalgo", "mejor temporada para viajar"],
    "consejos_de_viaje": ["qué consejos me das para viajar", "consejos para mi viaje", "recomendaciones para viajar"],
    "transporte_en_hidalgo": ["cómo me muevo por Hidalgo", "qué transporte hay en Hidalgo", "opciones de transporte en Hidalgo"],
    "hospedaje_en_hidalgo": ["dónde puedo hospedarme en Hidalgo", "opciones de hospedaje en Hidalgo", "hoteles en Hidalgo"],
    "actividades_en_hidalgo": ["qué hacer en Hidalgo", "actividades recomendadas en Hidalgo", "qué puedo hacer en Hidalgo", "actividades en Hidalgo"],
    "viaje_seguro": ["cómo viajar seguro", "consejos de seguridad para viajar", "es seguro viajar a Hidalgo"],
    "documentos_para_viajar": ["qué documentos necesito para viajar", "documentos necesarios para viajar a Hidalgo", "necesito pasaporte para viajar"],
    "presupuesto_viaje": ["cuánto cuesta viajar a Hidalgo", "presupuesto recomendado para viajar a Hidalgo", "gastos estimados para un viaje a Hidalgo","presupuesto para hidalgo"],
}

# Respuestas detalladas para turismo en Hidalgo
responses = {
    "saludo": [
        "¡Hola! Soy tu guía de turismo en Hidalgo. ¿En qué puedo ayudarte hoy?",
        "¡Bienvenido/a al maravilloso estado de Hidalgo! ¿Qué te gustaría conocer?",
        "Hola viajero/a. Estoy aquí para ayudarte a planear tu aventura en Hidalgo."
    ],
    "como_estas": ["Estoy bien, gracias",
                   "Bien, gracias por preguntar",
                   "Excelente"
    ],
    "despedida": [
        "¡Hasta pronto! Que tengas un excelente viaje por Hidalgo.",
        "Fue un placer ayudarte. ¡Disfruta mucho de tu estadía en Hidalgo!",
        "Nos vemos. No olvides probar los pastes de Real del Monte antes de irte."
    ],
    "pueblos_magicos": [
    "Hidalgo tiene 4 Pueblos Mágicos:\n- Huasca de Ocampo (el primero de México)\n- Mineral del Chico\n- Real del Monte\n- Zimapán.\nCada uno ofrece experiencias únicas.",
    "¡No te pierdas \nHuasca de Ocampo con sus prismas basálticos!\nMineral del Chico es perfecto para ecoturismo,\nReal del Monte tiene herencia minera inglesa,\ny Zimapán ofrece paisajes desérticos.",
    "Mis recomendaciones:\n1) Real del Monte para historia y pastes\n2) Huasca para paisajes\n3) Mineral del Chico para aventura\n4) Zimapán para termalismo."
    ],

    "gastronomia": [
        "La comida típica incluye: \n1) Barbacoa de horno de tierra \n2) Pastes (herencia minera inglesa) \n3) Mixiotes \n4) Escamoles (hueva de hormiga) \n5) Pulque y sus curados.",
        "Debes probar: \n- Barbacoa en Actopan \n- Pastes en Real del Monte \n- Mixiotes en Ixmiquilpan \n- Queso de Tenango \n- Pulque en Apan",
        "Platillos imperdibles: \n✓ Barbacoa estilo Hidalgo \n✓ Zacahuil (tamal gigante huasteco) \n✓ Tlacoyos de haba \n✓ Gusanos de maguey \n✓ Hongos silvestres de la sierra"
    ],
    "balnearios": [
    "Los mejores balnearios:\n1) Grutas Tolantongo en Cardonal (imperdible)\n2) El Géiser en Tecozautla\n3) Parque Acuático El Paraíso en Ixmiquilpan\n4) Aguas Termales de Tzindejé en Tasquillo\n5) Balneario San Antonio Regla en Huasca de Ocampo.",
    "Para aguas termales:\n- Grutas Tolantongo en Cardonal (aguas azules turquesa)\n- El Géiser en Tecozautla (aguas burbujeantes naturales)\n- Los Hervores (aguas termales medicinales).",
    "Recomendaciones:\n★ Grutas Tolantongo en Cardonal (complejo único)\n★ Parque Acuático El Paraíso en Ixmiquilpan (familiar)\n★ Las Ventanas en Mineral del Chico (vistas espectaculares)\n★ Tzindejé en Tasquillo (tranquilo y natural)."
    ],

    "zonas_arqueologicas": [
    "Principales zonas arqueológicas:\n1) Tula en Tula de Allende (famosa por los Atlantes)\n2) Xihuingo en Tepeapulco (pirámide de Ehécatl)\n3) Pañhú en Tecozautla (cultura Xajay)\n4) Huichapan en Huichapan (jeroglíficos otomíes).",
    "La zona arqueológica de Tula es la más importante, conocida por sus Atlantes de 4.5 m de altura.\nHorario: 9:00 a.m. a 5:00 p.m.\nCosto: $75 MXN.",
    "No te pierdas:\n- Tula en Tula de Allende (capital tolteca)\n- Xihuingo en Tepeapulco (cerca de Tepeapulco)\n- Cerro de la Mesa en Tulancingo (vestigios poco explorados)\n- Peña del Aire en Huasca de Ocampo (pinturas rupestres)."
    ],

    "ecoturismo": [
    "Mejores lugares:\n1) Parque Nacional El Chico en Mineral del Chico (senderismo y escalada)\n2) Corredor de la Montaña en Huasca, Mineral del Monte, Mineral del Chico, Omitlán y Atotonilco el Grande (tirolesa y rappel)\n3) Peñas de Xihuingo en Tepeapulco (escalada y exploración de petrograbados)\n4) Bosque de las Truchas en Huasca de Ocampo (paseos en lancha y pesca de truchas)\n5) Sótano de las Golondrinas en Aquismón, San Luis Potosí (observación de aves en temporada).",
    "Para aventura:\n- Parque Nacional El Chico en Mineral del Chico (rutas para todos los niveles)\n- Barranca de Metztitlán en Metztitlán (cañonismo)\n- Presa Requena en Tepeji del Río y Tula de Allende (kayak)\n- Peña del Cuervo en Mineral del Chico (escalada).",
    "Ecoturismo recomendado:\n▲ Senderismo en Mineral del Chico\n▲ Ciclismo en Huasca de Ocampo\n▲ Rappel en San Sebastián, Huasca de Ocampo\n▲ Avistamiento de aves en Tulancingo de Bravo."
    ],

    "festivales": [
    "Principales eventos:\n1) Feria de San Francisco en Pachuca (finales de septiembre a mediados de octubre)\n2) Festival Internacional del Paste en Real del Monte (octubre)\n3) Feria del Caballo en Tulancingo (15 de octubre)\n4) Feria de la Barbacoa en Actopan (alrededor del 8 de julio)\n5) Festival Mineral del Chico Brilla en Mineral del Chico (31 de diciembre).",
    "Calendario:\n• Marzo: Festival del Pulque y Gastronomía en San Agustín Tlaxiaca\n• Julio: Feria del Queso, Vino y Mezcal en Tula de Allende\n• Octubre: Feria Internacional de San Francisco en Pachuca\n• Noviembre: Festival de las Ánimas en Huasca de Ocampo.",
    "Festivales únicos:\n★ Festival del Hongo en Epazoyucan (agosto)\n★ Festival de Papalotes y Globos de Cantoya en Chilcuautla (agosto)\n★ Feria Regional Metropolitana de Tizayuca (febrero)."
    ],
    "museos": [
    "Museos destacados: \n1) Museo de Minería (Pachuca)\n2) Museo Nacional de Fotografía\n3) Museo del Paste (Real del Monte)\n4) Museo El Rehilete (interactivo)\n5) Museo de Arte Religioso (Actopan).",
    "Para cultura: \n- Museo de los Duendes (Huasca)\n- Museo de Medicina Laboral (Mineral del Chico)\n- Museo del Ferrocarril (Tula)\n- Museo del Juguete (Pachuca)",
    "Recomendaciones museísticas: \n• Museo de la Cultura Hñähñu (Ixmiquilpan)\n• Museo Comunitario de Zempoala\n• Sala de Arte Público David Ben Gurión"
    ],
    "clima": [
    "El clima varía: \n- Pachuca: 15-22°C (fresco)\n- Huasteca: 25-35°C (cálido)\n- Sierra: 10-18°C (frío).\nLa mejor época es de octubre a abril.",
    "Temporadas: \n• Seca (nov-may): ideal para visitar\n• Lluvias (jun-oct): paisajes verdes pero con chubascos\n• Invierno (dic-feb): frío en zonas altas",
    "Consejo: \nLleva capas de ropa porque en un día puedes experimentar diferentes climas según la altitud.\nLas noches en la sierra pueden ser frías incluso en verano."
    ],
    "transporte": [
    "Opciones: \n1) Autobuses desde CDMX (1.5h a Pachuca)\n2) Autobuses ETN/ADO\n3) Taxis y colectivos locales\n4) Renta de autos (recomendado para zonas rurales)\n5) Tours organizados.",
    "Cómo llegar: \n- Desde CDMX: Autopista México-Pachuca (85)\n- Desde Querétaro: Carretera 45\n- Desde Veracruz: Carretera 130.\nAeropuerto de Pachuca recibe vuelos nacionales.",
    "Transporte local: \n• Autobuses a pueblos mágicos desde Pachuca\n• Taxis colectivos (económicos)\n• Uber en ciudades principales\n• Bicicletas en Mineral del Chico"
    ],
    "hospedaje": [
    "Opciones: \n1) Hoteles boutique en haciendas\n2) Cabañas en la naturaleza\n3) Hostales económicos\n4) Glamping\n5) Hoteles urbanos en Pachuca.\nRecomiendo reservar con anticipación en temporada alta.",
    "Dónde quedarse: \n- Huasca: Haciendas históricas\n- Real del Monte: Hoteles con estilo inglés\n- Mineral del Chico: Cabañas ecoturísticas\n- Pachuca: Hoteles de cadena",
    "Experiencias únicas: \n★ Dormir en ex-hacienda pulquera\n★ Cabañas con vista a prismas basálticos\n★ Glamping en el bosque\n★ Hotel museo en Real del Monte"
    ],
    "artesanias": [
    "Artesanías típicas: \n1) Bordados Tenango (coloridos)\n2) Sarapes de lana\n3) Alfarería de barro\n4) Joyería de obsidiana\n5) Figuras de hoja de maíz.\nLos mejores lugares para comprar: Tianguis Artesanal de Pachuca y mercados locales.",
    "No te pierdas: \n- Bordados otomíes en Tenango de Doria\n- Alfarería en Tlahuelilpan\n- Textiles en Tulancingo\n- Objetos de ixtle en Actopan",
    "Souvenirs especiales: \n• Bordados Tenango (patrimonio cultural)\n• Sarapes de Tulancingo\n• Figuras de maguey\n• Joyería de plata estilo minero"
    ],
    "itinerarios": [
    "Itinerario 3 días: \nD1) Pachuca y Real del Monte\nD2) Huasca y Prismas Basálticos\nD3) Mineral del Chico.\nOpción alternativa: D1) Tula\nD2) Ixmiquilpan y balnearios\nD3) Actopan y gastronomía.",
    "Ruta de 5 días: \n1) Pachuca\n2) Real del Monte\n3) Huasca\n4) Mineral del Chico\n5) Zimapán.\nIncluye: historia, naturaleza, gastronomía y relax.",
    "Fin de semana: Sábado: \nMañana en Real del Monte, tarde en Huasca.\nDomingo: Todo el día en Grutas Tolantongo.\nOpción express: Sábado: Tula y Tepetitlán.\nDomingo: Actopan y Ixmiquilpan."
    ],
    "historia": [
    "Hidalgo tiene: \n- Herencia tolteca (Tula)\n- Tradición minera (Real del Monte)\n- Cultura otomí\n- Influencia inglesa (pastes)\n- Revolución industrial (ferrocarril).\nFue fundado en 1869.",
    "Datos históricos: \n• Los toltecas dominaron la región\n• Los españoles explotaron plata\n• Minería inglesa en el s.XIX\n• Cuna de la Revolución Industrial en México\n• Estado joven (creado después de la Independencia)",
    "Sabías que: \n- Real del Monte tiene el primer cementerio inglés en América\n- Pachuca fue pionera en fútbol en México\n- La plata de Hidalgo financió la industrialización del país"
    ],
    "fotografia": [
    "Mejores spots: \n1) Prismas Basálticos (Santa María Regla)\n2) Peña del Cuervo (Mineral del Chico)\n3) Presa San Antonio\n4) Cascada de la Reforma (Pachuca)\n5) Calles de Real del Monte.\nMejor luz: amanecer en Prismas, atardecer en Peña del Cuervo.",
    "Para Instagram: \n• Puente de Dios (Tolantongo)\n• Hacienda Santa María Regla\n• Minas de Acosta\n• Mercado de Pachuca\n• Parroquia de Real del Monte",
    "Fotos obligadas: \n- Atlantes de Tula al amanecer\n- Laberintos de los Prismas\n- Calles empedradas de Mineral del Chico\n- Vista panorámica desde el Monumento al Cristo Rey"
    ],

    "viaje_familiar": [
    "Actividades familiares:\n1) Museo El Rehilete (Pachuca)\n2) Parque Acuático El Paraíso (Ixmiquilpan)\n3) Teleférico de Pachuca\n4) Granja Didáctica en Huasca\n5) Vivero de Truchas en Mineral del Chico.",
    "Con niños:\n- Museo de los Duendes (Huasca)\n- Parque Ecológico Cubitos\n- Balnearios con toboganes\n- Tren Turístico en Real del Monte\n- Visita a haciendas pulqueras",
    "Diversión familiar:\n★ Museo del Juguete Antiguo\n★ Parque David Ben Gurión\n★ Cuevas de Xoxafi\n★ Parque Acuático Ojo de Agua\n★ Granja Las Américas"
    ],
    "viaje_romantico": [
    "Para parejas:\n1) Cena en Hacienda Santa María Regla\n2) Paseo en globo sobre Prismas\n3) Noche en cabaña con chimenea\n4) Spa en Tolantongo\n5) Paseo al atardecer en Real del Monte.",
    "Escapada romántica:\n- Masajes en aguas termales\n- Cena con vista al lago\n- Recorrido en tranvía antiguo\n- Noche en hotel boutique\n- Vuelo en parapente juntos",
    "Experiencias íntimas:\n★ Jacuzzi privado en Tolantongo\n★ Cata de vinos en Huasca\n★ Recorrido fotográfico en pareja\n★ Noche de estrellas en el bosque"
    ],
    "viaje_aventura": [
    "Aventura extrema:\n1) Rappel en Barranca de Metztitlán\n2) Tirolesa en Corredor de la Montaña\n3) Cañonismo en San Sebastián\n4) Ciclismo de montaña en El Chico\n5) Espeleología en grutas de Xoxafi.",
    "Para adrenalina:\n- Puenting en Peña del Aire\n- Rafting en ríos de la Huasteca\n- Escalada en Peñas Cargadas\n- Bici de montaña en Cerro San Pedro\n- Senderismo nocturno",
    "Retos aventureros:\n★ Recorrer la Ruta del Pulque en bici\n★ Descender el Sótano de las Golondrinas\n★ Cruzar puentes colgantes en Huasca\n★ Explorar minas abandonadas"
    ],
    "presupuesto": [
    "Costos aproximados:\n- Hospedaje económico: $400-800 MXN/noche\n- Comida: $100-250 MXN/platillo\n- Transporte local: $50-150 MXN/trayecto\n- Atracciones: $50-300 MXN/entrada.\nPresupuesto diario promedio: $800-1500 MXN/persona.",
    "Cómo ahorrar:\n• Usar transporte colectivo\n• Comer en mercados locales\n• Visitar atracciones gratuitas (plazas, miradores)\n• Hospedarse en hostales o cabañas compartidas",
    "Lujos vs economía:\nHoteles boutique ($2000+) vs posadas ($500).\nRestaurantes finos ($500+) vs fondas ($100).\nTours privados vs transporte público."
    ],
    "seguridad": [
    "Hidalgo es seguro para turistas, pero recomiendo:\n1) No mostrar objetos de valor\n2) Evitar zonas solitarias de noche\n3) Respetar señalamientos en áreas naturales\n4) Usar solo taxis autorizados\n5) Guardar copia de documentos importantes.",
    "Zonas más seguras:\n• Pueblos Mágicos\n• Áreas turísticas de Pachuca\n• Balnearios establecidos\n• Sitios arqueológicos con vigilancia",
    "Precauciones:\n- En carretera, conducir de día\n- En ciudades, no dejar objetos en auto visible\n- En naturaleza, seguir rutas marcadas\n- Tener seguro de viaje"
    ],
    "tours": [
    "Tours recomendados:\n1) Ruta del Paste (Real del Monte)\n2) Tour de las Haciendas\n3) Recorrido por Prismas Basálticos\n4) Experiencia Pulquera\n5) Tour Fotográfico Nocturno.\nSe pueden contratar en oficinas de turismo o hoteles.",
    "Excursiones populares:\n• Tour de un día a Tolantongo\n• Recorrido minero en Real del Monte\n• Ruta del vino y queso\n• Tour de leyendas en Pachuca\n• Avistamiento de aves",
    "Experiencias guiadas:\n★ Taller de bordado Tenango\n★ Cata de pulques artesanales\n★ Recorrido arquitectónico\n★ Tour gastronómico por mercados"
    ],
    "temporada_alta": [
    "Temporadas más concurridas:\n- Semana Santa\n- Verano (julio-agosto)\n- Puentes vacacionales\n- Festivales importantes (octubre-noviembre)\n- Día de Muertos.\nVentaja: más actividades disponibles.\nDesventaja: más gente y precios más altos.",
    "En temporada alta:\n• Reservar con 2-3 meses anticipación para Tolantongo\n• Llegar temprano a atracciones populares\n• Esperar tráfico en carreteras principales",
    "Eventos que atraen multitudes:\n★ Feria de Pachuca (octubre)\n★ Festival del Paste (julio)\n★ Semana Santa en pueblos mágicos\n★ Día de Muertos en Huasca"
    ],
    "temporada_baja": [
    "Temporada baja ventajas:\n- Mayo-junio y septiembre\n- Menos multitudes\n- Mejores precios\n- Facilidad para reservar\n- Clima aún agradable.\nDesventaja: Algunas atracciones pueden tener horarios reducidos.",
    "Mejores ofertas:\n• Hoteles con 30-50% descuento\n• Paquetes turísticos promocionales\n• Tours más personalizados\n• Restaurantes menos llenos",
    "Consejo:\nAprovecha la temporada baja para visitar lugares normalmente saturados como Tolantongo o los Pueblos Mágicos, pero verifica que todo esté abierto."
    ],
    "lugares_ocultos": [
    "Joyas poco conocidas:\n1) Cascada El Arenal (Tlanchinol)\n2) Pueblo Fantasma de Mineral del Monte\n3) Cañón de la Olla (Tulancingo)\n4) Manantiales de Tizayuca\n5) Cerro de las Navajas (obsidiana).",
    "Secretos locales:\n• Bosque de los Enamorados (Huasca)\n• Túneles bajo Real del Monte\n• Pinturas rupestres en Tula\n• Antigua estación del ferrocarril en Pachuca",
    "Fuera del radar:\n- Peña del Zumate (vistas espectaculares)\n- Presa Jales (paisaje surreal)\n- Ex-hacienda de San Miguel Regla\n- Capilla del Señor de Zelontla"
    ],
    "compras": [
    "Dónde comprar:\n1) Mercado Benito Juárez (Pachuca)\n2) Tianguis artesanal de Real del Monte\n3) Talleres de bordado en Tenango\n4) Tiendas de plata en Mineral del Chico\n5) Mercado de pulques en Apan.",
    "Souvenirs únicos:\n- Bordados otomíes\n- Quesos locales\n- Artesanías de maguey\n- Dulces de leche\n- Miniaturas de prismas basálticos",
    "Compras recomendadas:\n• Plata estilo minero\n• Sarapes de lana\n• Cerámica de alta temperatura\n• Figuras de hoja de maíz\n• Curados de pulque"
    ],
    "vida_nocturna": [
    "Noche en Hidalgo:\n1) Zona Plateada en Pachuca (bares y antros)\n2) Pubs mineros en Real del Monte\n3) Eventos en haciendas de Huasca\n4) Cantinas tradicionales en Tulancingo\n5) Fogatas en balnearios.",
    "Para salir:\n- Bar Minero (Real del Monte)\n- Terraza 1810 (Pachuca)\n- Pulquerías tradicionales\n- Eventos culturales nocturnos",
    "Experiencias nocturnas:\n★ Noche de leyendas en Pachuca\n★ Observación de estrellas en el bosque\n★ Cena con mariachi en hacienda\n★ Recorrido por cantinas históricas"
    ],
    "flora_fauna": [
    "Naturaleza destacada:\n1) Reserva de la Biosfera Barranca de Metztitlán\n2) Bosque de Oyamel en El Chico\n3) Santuario del Cacto en Ixmiquilpan\n4) Aves migratorias en Tulancingo\n5) Mariposas monarca (en temporada).",
    "Especies emblemáticas:\n- Águila real\n- Lince\n- Venado cola blanca\n- Cactáceas endémicas\n- Orquídeas silvestres",
    "Para amantes de la naturaleza:\n★ Avistamiento de aves en la Huasteca\n★ Recorrido botánico en El Chico\n★ Safari fotográfico en el Mezquital\n★ Observación de mariposas"
    ],
    "patrimonio": [
    "Patrimonios:\n1) Acueducto del Padre Tembleque (UNESCO)\n2) Zona Arqueológica de Tula\n3) Centro Histórico de Pachuca\n4) Haciendas pulqueras\n5) Arquitectura minera inglesa en Real del Monte.",
    "Cultural:\n• Camino Real de Tierra Adentro\n• Tradición del Paste\n• Bordado Tenango\n• Fiestas indígenas\n• Música huasteca",
    "Patrimonio vivo:\n- Procesiones religiosas\n- Fiestas patronales\n- Mercados tradicionales\n- Cocina ancestral\n- Lenguas indígenas"
    ],
    "religion": [
    "Sitios religiosos:\n1) Santuario del Señor de Zelontla\n2) Catedral de Pachuca\n3) Parroquia de Real del Monte\n4) Capillas franciscanas\n5) Ceremonias otomíes en la Huasteca.",
    "Peregrinaciones:\n• Cristo Rey (Pachuca)\n• Señor de las Maravillas (El Arenal)\n• San Francisco (Pachuca)\n• Virgen de Guadalupe (diciembre en todo el estado)",
    "Arquitectura religiosa:\n- Exconvento de San Francisco\n- Templo de la Asunción (Actopan)\n- Capillas mineras\n- Ermitas rurales"
    ],

    "cultura_viva": [
    "Experiencias culturales:\n1) Taller de bordado Tenango(Tenango de Doria)\n2) Ceremonia otomí\n3) Fiesta del Pulque (Apan)\n4) Danza de los Arcos\n5) Procesión del Silencio (Semana Santa).",
    "Comunidades indígenas:\n• Valle del Mezquital (otomíes)\n• Huasteca (náhuatl)\n• Sierra Alta (tepehuas)\n• Zona Tulancingo (mixtecos)",
    "Tradiciones vivas:\n- Elaboración de pulque\n- Alfarería tradicional\n- Medicina herbolaria\n- Música con violín huasteco\n- Fiestas patronales"
    ],
    "cafe": [
    "Ruta del café:\n1) Fincas en Huasca\n2) Cafetaleros de Zacualtipán\n3) Talleres de tostado en Tlanchinol\n4) Catas en Pachuca\n5) Café de altura de la Sierra Alta.\nTemporada de cosecha: noviembre-marzo.",
    "Cafés especiales:\n• Café de la Sierra de Tenango\n• Variedad Bourbon\n• Procesado honey\n• Tostado medio\n• Mezclas con cacao local",
    "Experiencias cafetaleras:\n★ Recorrido por plantaciones\n★ Taller de catación\n★ Preparación métodos alternativos\n★ Compra directa al productor"
    ],
    "pulque": [
    "Pulque hidalguense:\n1) Haciendas pulqueras (Apan, Zempoala)\n2) Tinacales tradicionales\n3) Curados (sabores: apio, avena, guayaba)\n4) Feria del Pulque (marzo)\n5) Ruta del Maguey.",
    "Para probar:\n• Pulque natural\n• Curados artesanales\n• Nieves de pulque\n• Pan de pulque\n• Mixiotes con pulque",
    "Experiencia pulquera:\n★ Visita a hacienda del s.XIX\n★ Demostración de raspado\n★ Cata guiada\n★ Taller de cocina con pulque"
    ],
    "vinos": [
    "Vinos locales:\n1) Viñedo San Juan (Tulancingo)\n2) Vinos de la Sierra Alta\n3) Uva misión en Zempoala\n4) Feria del Vino (julio)\n5) Maridajes con comida local.",
    "Varietales:\n• Malbec\n• Tempranillo\n• Syrah\n• Uva misión\n• Mezclas con frutas locales",
    "Enoturismo:\n★ Recorrido por viñedos\n★ Taller de maridaje\n★ Comida con vinos locales\n★ Compra directa de bodega"
    ],
    "cerveza": [
    "Cerveza artesanal:\n1) Cervecería Minera (Real del Monte)\n2) Cerveza Prismas Basálticos\n3) Taprooms en Pachuca\n4) Festival de Cerveza (octubre)\n5) Tours cerveceros.",
    "Estilos locales:\n• Porter con notas a café\n• IPA con maguey\n• Amber ale\n• Stout con chocolate\n• Cerveza de pulque",
    "Para cerveceros:\n★ Visita a cervecería pequeña\n★ Cata de cervezas artesanales\n★ Combo con pastes\n★ Taller de elaboración casera"
    ],
    "quesos": [
    "Quesos típicos:\n1) Queso de Tenango\n2) Queso ranchero\n3) Queso de cabra\n4) Queso con epazote\n5) Queso bola.\nMejores lugares: Tenango de Doria, Tulancingo y mercados locales.",
    "Variedades:\n• Queso añejo\n• Queso fresco con hierbas\n• Queso de ajo\n• Queso ahumado\n• Requesón",
    "Experiencia quesera:\n★ Visita a granja lechera\n★ Taller de elaboración\n★ Maridaje con vinos\n★ Ruta de queserías"
    ],
    "dulces": [
    "Dulces tradicionales:\n1) Jamoncillos\n2) Alegrías de amaranto\n3) Dulce de leche\n4) Frutas cristalizadas\n5) Cocadas.\nLugares famosos: Pachuca, Actopan y Tulancingo.",
    "Para golosos:\n• Palanquetas de cacahuate\n• Ate de membrillo\n• Chocolate de metate\n• Garapiñados\n• Cocadas con pulque",
    "Ruta dulce:\n★ Taller de dulces tradicionales\n★ Mercado de dulces típicos\n★ Postres con mezcal\n★ Degustación guiada"
    ],
    "vegetariano": [
    "Opciones vegetarianas:\n1) Hongos silvestres\n2) Quelites\n3) Tlacoyos de haba\n4) Quesadillas de huitlacoche\n5) Postres de amaranto.\nRestaurantes recomendados: Pachuca y Pueblos Mágicos tienen cada vez más opciones.",
    "Platos veganos:\n• Mixiotes de hongos\n• Sopa de hongos\n• Tamales de quelites\n• Enfrijoladas\n• Aguas frescas de frutas locales",
    "Comida consciente:\n★ Restaurantes con huerto propio\n★ Cocina tradicional adaptada\n★ Talleres de cocina vegetariana\n★ Mercados orgánicos"
    ],
    "accesibilidad": [
    "Lugares accesibles:\n1) Museo El Rehilete(Pachuca)\n2) Centro de Pachuca\n3) Algunas zonas de Real del Monte\n4) Balnearios con instalaciones adaptadas\n5) Teleférico de Pachuca.\nRecomiendo llamar con anticipación para confirmar accesibilidad.",
    "Para movilidad reducida:\n• Rampas en centros históricos\n• Hoteles con habitaciones adaptadas\n• Transportes especializados\n• Baños accesibles en atracciones principales",
    "Consejos:\n- Planear ruta con anticipación\n- Verificar accesibilidad en lugares naturales\n- Considerar tours privados adaptados\n- Llevar documentación médica importante"
    ],
    "mascotas": [
    "Pet friendly:\n1) Algunas cabañas en Mineral del Chico\n2) Hoteles selectos en Pachuca\n3) Áreas de camping\n4) Parques específicos\n5) Algunos balnearios.\nSiempre verificar políticas con anticipación.",
    "Para viajar con mascotas:\n• Parques para perros en ciudades\n• Veterinarias 24hrs en Pachuca\n• Hospedajes con áreas verdes\n• Restaurantes con terrazas pet-friendly",
    "Recomendaciones:\n- Llevar cartilla de vacunación\n- Identificación con datos de contacto\n- Correa en todo momento\n- Kit de primeros auxilios para mascotas"
    ],
    "lluvias": [
    "Qué hacer si llueve:\n1) Museos en Pachuca\n2) Talleres de artesanías\n3) Visitar haciendas históricas\n4) Templos y galerías\n5) Cafeterías y restaurantes temáticos.\nLa lluvia suele ser por las tardes en temporada.",
    "Actividades bajo techo:\n• Museo de Minería\n• Taller de bordado Tenango\n• Cata de pulques\n• Cine en Pachuca\n• Visita a fábrica de pastes",
    "Plan B:\n- Recorrido por galerías de arte\n- Visita a mercados cubiertos\n- Taller de cocina tradicional\n- Té en cafeterías históricas\n- Spa en hotel boutique"
    ],
    "frio": [
    "Invierno en Hidalgo:\n1) Festejos navideños\n2) Chocolate caliente y pan dulce\n3) Fogatas en cabañas\n4) Spa con aguas termales\n5) Paisajes con neblina.\nEn zonas altas (Mineral del Chico) puede bajar a 0°C.",
    "Para el frío:\n• Ropa térmica\n• Botas impermeables\n• Guantes y gorros\n• Bebidas calientes (atole, ponche)\n• Alimentos calóricos (barbacoa, consomé)",
    "Experiencias invernales:\n★ Navidad en Real del Monte\n★ Año Nuevo en cabaña con chimenea\n★ Recorrido por mercados navideños\n★ Taller de chocolate artesanal"
    ],
    "calor": [
    "Verano en Hidalgo:\n1) Balnearios naturales\n2) Noches frescas en la sierra\n3) Aguas frescas tradicionales\n4) Visitas temprano/tarde\n5) Ropa ligera y sombrero.\nEn la Huasteca puede superar 35°C.",
    "Para refrescarse:\n• Paletas de frutas locales\n• Baños en ríos y presas\n• Visita a cuevas frescas\n• Bebidas frías (tepache, limonadas)\n• Comidas ligeras (ensaladas, ceviches)",
    "Consejos veraniegos:\n- Protector solar obligatorio\n- Gorra o sombrero\n- Hidratación constante\n- Evitar horas pico de sol\n- Ropa de algodón ligera"
    ],

    "fotografia_nocturna": [
    "Fotografía nocturna: \n1) Prismas Basálticos iluminados\n2) Pachuca desde el Monumento al Cristo\n3) Calles de Real del Monte\n4) Vía Láctea en zonas rurales\n5) Fuentes iluminadas de Pachuca. Equipo recomendado: trípode y lente gran angular.",
    "Spots nocturnos: \n• Puente de Dios (iluminación natural)\n• Haciendas iluminadas\n• Plazas principales\n• Eventos de luces\n• Observatorios astronómicos",
    "Para fotógrafos: \n★ Talleres de fotografía nocturna\n★ Tours especializados\n★ Eventos de astrofotografía\n★ Alquiler de equipo local"
    ],
    "estrellas": [
    "Observación estrellas:\n 1) Parque Nacional El Chico\n2) Zonas rurales de Huasca\n3) Cerro de las Ventanas (Huasca de Ocampo)\n4) Presa San Antonio (Pachuca)\n5) Comunidades alejadas. Mejor época: noches despejadas de noviembre a marzo.",
    "Para astronomía: \n• Telescopios en algunos hoteles\n• Tours de observación\n• Festivales astronómicos\n• Miradores especializados\n• Talleres de constelaciones",
    "Experiencia estelar: \n★ Noche de estrellas en cabaña\n★ Taller de astrofotografía\n★ Recorrido guiado por constelaciones\n★ Cena bajo las estrellas"
    ],
    "senderos": [
    "Senderos destacados: \n1) Parque El Chico (varios niveles)\n2) Peña del Cuervo\n3) Prismas Basálticos\n4) Cerro de las Ventanas\n5) Bosque de las Truchas. Recomendación: llevar agua, calzado adecuado y seguir señalamientos.",
    "Rutas para caminar: \n• Sendero interpretativo en Mineral del Chico\n• Camino a cascadas\n• Ruta del silencio (meditativa)\n• Caminos reales históricos\n• Veredas ecológicas",
    "Senderismo responsable: \n- No salirse de los caminos marcados\n- Llevar basura de vuelta\n- Respetar flora y fauna\n- Avisar sobre tu ruta\n- Usar bloqueador biodegradable"
    ],
    "cascadas": [
    "Cascadas impresionantes: \n1) Cascada de la Reforma\n2) Salto del Agua (Tlanchinol)\n3) Cascadas de Tolantongo\n4) Salto de Tzindejé\n5) Cascada El Arenal. Mejor época: después de lluvias (junio-octubre).",
    "Para visitar cascadas: \n• Calzado antiderrapante\n• Traje de baño\n• Toalla\n• Protector solar biodegradable\n• Cámara resistente al agua",
    "Cascadas escondidas: \n★ Salto de Agua en San Bartolo\n★ Cascadas de Santa María Amajac\n★ Caída de agua en Acatlán\n★ Ojo de Agua en Tlahuelilpa"
    ],
    "grutas": [
    "Grutas para explorar: \n1) Grutas Tolantongo\n2) Grutas Xoxafi\n3) Grutas de la Estrella\n4) Cuevas de Texcatzongo\n5) Grutas de Tecozautla. Algunas requieren guía y equipo especial.",
    "Espeleología: \n• Formaciones únicas\n• Ríos subterráneos\n• Fauna cavernícola\n• Temperatura constante\n• Experiencia mística",
    "Consejos para grutas: \n- Usar calzado cerrado antiderrapante\n- Llevar lámpara\n- No tocar formaciones\n- Seguir al guía\n- Respetar señalizaciones"
    ],
    "miradores": [
    "Mejores miradores: \n1) Peña del Cuervo (El Chico)\n2) Monumento al Cristo Rey (Pachuca)\n3) Cerro de las Ventanas\n4) Prismas Basálticos\n5) Peña del Aire. Ideal para amaneceres y atardeceres.",
    "Vistas panorámicas: \n• Teleférico de Pachuca\n• Torre de Reloj\n• Hacienda Santa María Regla\n• Presa San Antonio\n• Cerro San Pedro",
    "Fotografía en miradores:\n ★ Amanecer en Prismas Basálticos\n★ Atardecer desde Peña del Cuervo\n★ Vista nocturna de Pachuca\n★ Panorámica del Valle del Mezquital"
    ],
    "flores": [
    "Jardines y flores: \n1) Jardín Botánico de Mineral del Chico\n2) Tulipanes en Apan\n3) Orquídeas en la Huasteca\n4) Cactáceas en el Mezquital\n5) Campos de girasoles. Temporada de floración varía según especie.",
    "Para amantes de flores: \n• Viveros locales\n• Mercados de plantas\n• Fincas florícolas\n• Talleres de arreglos florales\n• Rutas de jardines secretos",
    "Festivales florales: \n★ Feria de la Nochebuena (Tizayuca)\n★ Exposición de orquídeas\n★ Festival del Tulipán\n★ Mercado de plantas medicinales"
    ],
    "mariposas": [
    "Mariposas en Hidalgo: \n1) Santuario Piedra Herrada (mariposa monarca, nov-mar)\n2) Mariposario de Huasca\n3) Jardines de polinizadores\n4) Avistamiento en la Huasteca\n5) Festival de la Mariposa (Tulancingo).",
    "Para observación: \n• Temporada de migración\n• Horarios de mayor actividad\n• Ropa de colores neutros\n• Binoculares\n• Guías de campo",
    "Experiencias: \n★ Taller de jardines para mariposas\n★ Fotografía de mariposas\n★ Visita a santuario monarca\n★ Recorrido con entomólogo"
    ],
    "aves": [
    "Avistamiento de aves: \n1) Humedales de Tulancingo\n2) Barranca de Metztitlán\n3) Bosques de El Chico\n4) Presa San Antonio\n5) Huasteca Hidalguense. Especies: colibríes, águilas, pájaros carpinteros.",
    "Para birdwatching: \n• Madrugar para mayor actividad\n• Binoculares esenciales\n• Guía de aves locales\n• Ropa discreta\n• Silencio durante observación",
    "Tours ornitológicos: \n★ Recorrido con experto local\n★ Taller de identificación\n★ Fotografía de aves\n★ Visita a nidos y hábitats"
    ],
    "caballos": [
    "Paseos a caballo: \n1) Haciendas de Huasca\n2) Ranchos en Mineral del Chico\n3) Rutas en la Huasteca\n4) Veredas de Real del Monte\n5) Campos de Apan. Opciones para todos los niveles, desde principiantes hasta expertos.",
    "Experiencias ecuestres: \n• Clases de equitación\n• Paseos al atardecer\n• Ruta del pulque a caballo\n• Visitas a criaderos\n• Competencias locales",
    "Para jinetes: \n★ Cabalgata por prismas basálticos\n★ Paseo por antiguos caminos mineros\n★ Ruta de haciendas\n★ Terapia con caballos"
    ],
    "bicicleta": [
    "Ciclismo: \n1) Parque El Chico (MTB)\n2) Ruta Huasca-Real del Monte\n3) Vía Verde (antiguo ferrocarril)\n4) Circuito en Tulancingo\n5) Rutas rurales. Alquiler disponible en algunos pueblos mágicos.",
    "Para ciclistas: \n• Rutas señalizadas\n• Talleres mecánicos locales\n• Grupos de ciclismo\n• Eventos deportivos\n• Alquiler de equipo",
    "Experiencias: \n★ Ruta del paste en bici\n★ Descenso de montaña\n★ Cicloturismo cultural\n★ Maratones ciclistas"
    ],
    "moto": [
    "Rutas para moto: \n1) Carretera Pachuca-Tulancingo\n2) Circuito de los Pueblos Mágicos\n3) Ruta de las Haciendas\n4) Camino a la Huasteca\n5) Vuelta al Valle del Mezquital. Precaución en curvas y climas cambiantes.",
    "Para motociclistas: \n• Talleres especializados\n• Grupos de ride\n• Puntos de encuentro\n• Rutas panorámicas\n• Eventos moteros",
    "Aventuras: \n★ Ruta minera en moto\n★ Recorrido por prismas basálticos\n★ Camino real tierra adentro\n★ Vuelta a la sierra alta"
    ],
    "auto": [
    "Road trips: \n1) Ruta de los Pueblos Mágicos\n2) Circuito Tolantongo\n3) Tour de Haciendas\n4) Ruta del Pulque\n5) Viaje por la Huasteca. Carreteras generalmente en buen estado, pero precaución en sierras.",
    "Para viaje en auto: \n• Estaciones de servicio\n• Talleres mecánicos\n• Rutas escénicas\n• Miradores en carretera\n• Lugares para comer",
    "Experiencias: \n★ Amanecer manejando a Tolantongo\n★ Atardecer en la carretera Pachuca-Real del Monte\n★ Ruta gastronómica en auto\n★ Recorrido fotográfico"
    ],

    "tren": [
    "Experiencias en tren: \n1) Tren Turístico Pachuca-Huasca (proyecto) \n2) Museo del Ferrocarril en Tula \n3) Antiguas estaciones mineras \n4) Vías verdes para caminata \n5) Eventos temáticos ferroviarios.",
    "Historia ferroviaria: \n• Primera línea México-Pachuca \n• Trenes ingleses en minas \n• Estaciones restauradas \n• Locomotoras históricas \n• Rutas comerciales antiguas",
    "Para amantes del tren: \n★ Visita a talleres ferroviarios \n★ Fotografía de trenes antiguos \n★ Recorrido por vías abandonadas \n★ Museos temáticos"
    ],
    "teleferico": [
    "Teleféricos: \n1) Teleférico de Pachuca (vistas panorámicas) \n2) Proyecto en Mineral del Chico \n3) Antiguos sistemas mineros \n4) Atracciones temporales en festivales. Horario típico: 10am-6pm.",
    "Experiencias aéreas: \n• Vistas de 360° \n• Fotografía desde altura \n• Atardeceres impresionantes \n• Conexión entre puntos turísticos \n• Historia de transporte",
    "Para disfrutar: \n★ Recorrido al atardecer \n★ Fotografía panorámica \n★ Experiencia con niños \n★ Combinar con otros atractivos"
    ],
    "globo": [
    "Vuelos en globo: \n1) Huasca de Ocampo (sobre Prismas Basálticos) \n2) Valle de Tulancingo \n3) Eventos especiales en Pachuca \n4) Paquetes turísticos combinados. Mejor horario: amanecer para mejores condiciones.",
    "Para volar: \n• Reservación anticipada \n• Ropa abrigadora \n• Cámara fotográfica \n• Certificación de operadores \n• Instrucciones de seguridad",
    "Experiencias: \n★ Vuelo sobre haciendas \n★ Amanecer desde el aire \n★ Fotografía aérea \n★ Vuelos temáticos (novios, aniversarios)"
    ],
    "parapente": [
    "Parapente: \n1) Cerro San Pedro (Pachuca) \n2) Mineral del Chico \n3) Zonas aprobadas en la Sierra \n4) Eventos deportivos \n5) Cursos para principiantes. Requiere condiciones climáticas específicas y guías certificados.",
    "Para volar: \n• Equipo certificado \n• Instructores calificados \n• Condiciones climáticas ideales \n• Seguro de viaje \n• Niveles para todos",
    "Aventuras: \n★ Vuelo tandem con instructor \n★ Curso básico de parapente \n★ Competencias locales \n★ Fotografía aérea"
    ],
    "pesca": [
    "Pesca deportiva: \n1) Presa Requena (Ixmiquilpan)\n2) Presa San Antonio(Tezontepec de Aldama) \n3) Río Amajac (Tasquillo)\n4) Presa Endhó (Tasquillo)\n5) Lagos en la Huasteca(San Felipe Orizatlán). Especies: trucha, lobina, carpa. Requiere permiso de pesca.",
    "Para pescar: \n• Temporadas permitidas \n• Equipo adecuado \n• Guías locales \n• Licencia de pesca \n• Respeto a vedas",
    "Experiencias: \n★ Pesca de trucha en bosque \n★ Torneos deportivos \n★ Talleres de pesca con mosca \n★ Cocina de pescado fresco"
    ],
    "camping": [
    "Zonas para acampar: \n1) Parque El Chico \n2) Áreas de Huasca \n3) Cerca de Prismas Basálticos \n4) Presa San Antonio \n5) Bosques de la Sierra. Algunos lugares requieren permiso. Lleva equipo para clima frío en noches.",
    "Para campistas: \n• Áreas designadas \n• Reglas de cada lugar \n• Equipo adecuado \n• Seguridad básica \n• Respeto a naturaleza",
    "Experiencias: \n★ Noche de estrellas en tienda \n★ Fogata con historias locales \n★ Amanecer en bosque \n★ Taller de campismo"
    ],
    "cabana": [
    "Cabañas encantadoras: \n1) Cabañas en Mineral del Chico \n2) Hospedaje en Huasca \n3) Refugios en El Chico \n4) Cabañas con vista a Prismas \n5) Alojamientos rústicos en la Sierra. Desde económicas hasta de lujo con jacuzzi.",
    "Tipos de cabañas: \n• Rústicas de madera \n• Con chimenea \n• Tipo árbol \n• Con vista panorámica \n• Ecológicas",
    "Experiencias únicas: \n★ Despertar en bosque \n★ Cabaña sobre río \n★ Noche con fogata privada \n★ Jacuzzi bajo las estrellas"
    ],
    "lujo": [
    "Experiencias de lujo: \n1) Haciendas boutique \n2) Spas en aguas termales \n3) Tours privados \n4) Cenas gourmet \n5) Traslados en helicóptero (opcional). Lugares destacados: Hotel Hacienda del Marqués, Casa Real del Monte.",
    "Para viaje premium: \n• Servicio personalizado \n• Guías privados \n• Experiencias exclusivas \n• Gastronomía de autor \n• Tratamientos spa",
    "Lujos recomendados: \n★ Masaje en gruta termal \n★ Cata de vinos privada \n★ Vuelo en globo VIP \n★ Cena con chef personal"
    ],
    "economico": [
    "Viaje económico: \n1) Hospedaje en hostales \n2) Comida en mercados \n3) Transporte público \n4) Atracciones gratuitas (plazas, miradores) \n5) Tours autoguiados. Presupuesto diario posible: $500-800 MXN/persona.",
    "Para ahorrar: \n• Viajar en temporada baja \n• Usar apps de transporte \n• Comprar artesanía directo a productores \n• Caminar en ciudades \n• Llevar snacks y agua",
    "Consejos económicos: \n- Dormir en cabañas compartidas \n- Comer donde comen los locales \n- Usar tours gratuitos \n- Priorizar experiencias gratuitas"
    ],
    "sostenible": [
    "Turismo sostenible: \n1) Eco-alojamientos \n2) Tours comunitarios \n3) Productos locales \n4) Transporte compartido \n5) Respeto a culturas indígenas. Lugares destacados: EcoParque El Hayal, comunidades otomíes.",
    "Para viaje responsable: \n• Reducir plásticos \n• Respetar culturas locales \n• Comprar artesanía justa \n• Consumo local \n• Huella ecológica mínima",
    "Experiencias sostenibles: \n★ Voluntariado en comunidades \n★ Taller de agricultura orgánica \n★ Recorrido de conservación \n★ Alojamiento ecológico"
    ],

    "hidalgo": ["Hidalgo es un estado de México conocido por su rica historia, belleza natural y cultura. Destacan sus pueblos mágicos, como Real del Monte y Huasca de Ocampo, y su gastronomía."
    ],
    "la_huasteca": ["La Huasteca es una región cultural que abarca varias entidades federativas, incluida Hidalgo. Es famosa por su biodiversidad, paisajes impresionantes y tradiciones indígenas."
    ],
    "sierra_alta": ["La Sierra Alta es una región montañosa en Hidalgo, conocida por su clima fresco y sus paisajes de bosques y cañones. Es un excelente destino para ecoturismo."
    ],
    "sierra_baja": ["La Sierra Baja se caracteriza por sus paisajes semiáridos, donde se encuentran comunidades rurales. Su biodiversidad es notable, aunque su clima es más cálido."
    ],
    "sierra_gorda": ["La Sierra Gorda es una región montañosa rica en flora y fauna. Es famosa por su biodiversidad, incluyendo especies endémicas y áreas protegidas como la Reserva de la Biosfera de la Sierra Gorda."
        ],
    "sierra_oriental": ["La Sierra Oriental de Hidalgo está formada por montañas y valles que ofrecen hermosos paisajes. Su clima es variado, con zonas templadas y cálidas, y una gran biodiversidad."
        ],
    "valle_de_tulancingo": ["El Valle de Tulancingo es una región agrícola de Hidalgo, conocida por su producción de hortalizas y cereales. Además, es famoso por su cercanía a sitios arqueológicos y su clima templado."
        ],
    "cuenca_minera": ["La Cuenca Minera de Hidalgo es una región que ha sido histórica por su extracción de minerales, especialmente plata. Aún conserva vestigios de su actividad minera y su rica historia industrial."
        ],
    "altiplano_pulquero": ["El Altiplano Pulquero es una región de Hidalgo conocida por su producción tradicional de pulque, bebida prehispánica. Además, es una zona con hermosos paisajes y comunidades dedicadas a la agricultura."
        ],
    "cuenca_de_mexico": ["La Cuenca de México es una extensa depresión geográfica que abarca el Valle de México, una de las áreas urbanas más grandes del mundo. Históricamente fue el centro del Imperio Mexica."
        ],
    "el_mezquital": ["El Mezquital es una región en Hidalgo que abarca zonas áridas y semiáridas, con una flora típica del desierto. A pesar de su clima, es hogar de comunidades indígenas que mantienen sus tradiciones."
        ],
    "quiero_viajar": ["¡Qué emocionante! Hidalgo tiene muchos lugares increíbles para visitar. ¿Te interesa más el ecoturismo, la historia o la cultura? Puedo recomendarte algunos destinos."
        ],
    "mejor_epoca_para_viajar": ["La mejor época para visitar Hidalgo es de octubre a abril, cuando el clima es más templado y puedes disfrutar de las actividades al aire libre."
        ],
    "consejos_de_viaje": ["Mi consejo es que lleves ropa cómoda para caminar, especialmente si vas a visitar los Pueblos Mágicos. También lleva protector solar y agua, y no olvides reservar con anticipación para los lugares más populares."
        ],
    "transporte_en_hidalgo": ["En Hidalgo, puedes moverte en autobuses, taxis y transportes locales. Para distancias más largas, te recomiendo alquilar un auto o tomar un autobús de línea. También hay rutas de transporte entre los principales destinos turísticos."
        ],
    "hospedaje_en_hidalgo": ["Hidalgo ofrece una variedad de hospedajes, desde cabañas en la naturaleza hasta hoteles boutique en las principales ciudades. Puedes encontrar opciones en Pachuca, Huasca de Ocampo o Mineral del Chico."
        ],
    "actividades_en_hidalgo": ["En Hidalgo puedes disfrutar de actividades como senderismo en la Sierra Alta, explorar los Pueblos Mágicos como Real del Monte, visitar balnearios como Grutas Tolantongo o conocer los sitios arqueológicos de Tula."
    ],
    "viaje_seguro": ["Es importante que sigas las recomendaciones de seguridad local. Evita caminar por zonas deshabitadas durante la noche y siempre ten a mano los números de emergencia. Hidalgo es generalmente seguro, pero siempre es bueno estar preparado."
        ],
    "documentos_para_viajar": ["Para viajar dentro de México, no necesitas pasaporte si eres mexicano, pero sí tu identificación oficial. Si eres extranjero, asegúrate de tener tu visa o pasaporte vigente para ingresar al país."
        ],
    "presupuesto_viaje": ["El presupuesto depende de las actividades que quieras realizar y el tipo de hospedaje que elijas. Un viaje económico a Hidalgo puede costar alrededor de 2000-3000 MXN por un fin de semana, mientras que si buscas más comodidades, el presupuesto podría subir."
        ],
    "default": [
        "No estoy seguro de entender. ¿Podrías reformular tu pregunta?",
        "Mi especialidad es el turismo en Hidalgo. ¿En qué puedo ayudarte?",
        "No tengo información sobre eso. ¿Quieres saber algo sobre Pueblos Mágicos, gastronomía o atracciones de Hidalgo?"
    ]
}

# Función para limpiar y tokenizar texto
def limpiar_texto(texto):
    # Convertir a minúsculas y quitar acentos
    texto = unidecode.unidecode(texto.lower())
    # Tokenizar
    tokens = word_tokenize(texto)
    # Eliminar signos de puntuación
    tokens = [stemmer.stem(token) for token in tokens if token.isalpha() and token not in stop_words]
    return tokens


# Función para detectar intención
def detectar_intencion(texto_usuario):
    texto_limpio = unidecode.unidecode(texto_usuario.lower())  # Normaliza el input
    tokens = limpiar_texto(texto_usuario)  # Obtiene los tokens para búsqueda por palabras clave

    # Búsqueda exacta primero (compara ambos textos normalizados)
    for intencion, frases in intents.items():
        for frase in frases:
            if unidecode.unidecode(frase.lower()) in texto_limpio:
                return intencion

    # Búsqueda por tokens
    max_coincidencias = 0
    intencion_detectada = "default"

    for intencion, palabras_clave in intents.items():
        coincidencias = sum(1 for palabra in palabras_clave if stemmer.stem(palabra) in tokens)
        if coincidencias > max_coincidencias:
            max_coincidencias = coincidencias
            intencion_detectada = intencion

    return intencion_detectada if max_coincidencias > 0 else "default"


# Función para generar respuesta
def generar_respuesta(intencion):
    if intencion in responses:
        return random.choice(responses[intencion])
    else:
        return random.choice(responses["default"])


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()