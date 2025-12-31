import random
import unidecode
import string
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Descargar los recursos necesarios de nltk (si aún no lo has hecho)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# Inicializar el lematizador
lemmatizer = WordNetLemmatizer()

# Intenciones y palabras clave
intents = {
    "saludo": ["hola", "buenos", "buenas", "hey", "holi"],
    "como_estas": ["como estas", "que tal estas", "como va tu dia", "que tal va tu dia"],
    "despedida": ["adios", "hasta", "luego", "bye", "chau"],
    "clima": ["clima", "lluvia", "sol", "temperatura", "pronóstico"],
    "ayuda": ["ayuda", "necesito", "problema", "asistencia"],
    "agradecimiento": ["gracias", "agradezco", "muy amable"],
    "presentación": ["quién eres", "qué eres", "de qué se trata esto", "cuál es tu función"],
    "hora": ["qué hora es", "hora", "cuál es la hora", "me dices la hora"],
    "broma": ["cuéntame un chiste", "hazme reír", "bromea conmigo"],
    "información": ["información", "dame más detalles", "cuéntame más", "qué me puedes contar"],
    "feedback": ["me gustó", "no me gusta", "está bien", "no está bien", "perfecto", "no entiendo"],
    "ubicación": ["dónde estás", "donde te encuentras", "ubicación", "dirección"],
    "recomendación": ["recomiéndame algo", "qué me sugieres", "dame una sugerencia","sugerencia", "sugerencias"],
    "historia": ["cuéntame sobre la historia", "hablame de la historia", "información histórica","historia"],
    "cultura": ["qué me puedes contar sobre la cultura", "háblame de la cultura", "cultura local", "cultura"],
    "gastronomia": ["qué comidas típicas hay", "dime platos típicos", "recomienda comida", "comida", "grastonomia"],
    "transportes": ["cómo me desplazo", "información sobre transporte", "cómo llegar","transporte","llegar"],
    "educación": ["educacion""háblame sobre la educación", "cómo es el sistema educativo", "información educativa"],
    "turismo": ["lugares turísticos","lugar turístico","qué lugares turísticos hay", "recomendación de lugares", "destinos turísticos"],
    "deportes": ["deporte","qué deportes son populares", "información sobre deportes", "háblame de deportes"],
    "música": ["musica","cuéntame sobre la música local", "qué géneros musicales son populares", "música típica"],
    "libros": ["libros","libro","literatura","recomienda libros", "dime algún libro", "libros populares"],
    "tecnología": ["tecnologia","tecnologico","avance tecnologico","avances tecnologicos","qué avances tecnológicos hay", "información sobre tecnología", "novedades tecnológicas"],
    "salud": ["háblame sobre la salud", "información sobre la salud", "salud local","salud"],
    "seguridad": ["cómo es la seguridad", "información sobre seguridad", "¿es seguro?","seguridad","seguro"],
    "medio_ambiente": ["medio ambiente","qué hacer por el medio ambiente", "información sobre el medio ambiente", "cuidado del medio ambiente"],
    "festividades": ["qué fiestas hay", "háblame sobre festividades", "eventos festivos"],
    "economía": ["cuál es la situación económica", "información económica", "estado económico","economia"],
    "arte": ["qué tipo de arte se encuentra", "información sobre arte", "arte local","arte"],
    "científicos": ["quiénes son los científicos famosos", "háblame de la ciencia", "ciencia", "ciencias" ,"información sobre científicos"],
    "infraestructura": ["cómo es la infraestructura", "infraestructura", "información sobre infraestructura", "tecnologías en infraestructura"],
    "ecología": ["información sobre ecología", "ecologia", "cuidado del ecosistema", "cómo mejorar el medio ambiente","ecologia"],
    "idiomas": ["qué idiomas se hablan", "idiomas populares", "lenguas locales", "lenguas", "idioma"],
    "literatura": ["qué autores recomiendas", "cuéntame sobre literatura", "dame libros recomendados"],
    "cine": ["películas recomendadas", "qué película ver", "hablame de cine", "cine"],
    "teatro": ["obras de teatro", "teatro en Hidalgo", "recomendaciones teatrales", "obras de teatro", "teatro"],
    "fotografía": ["dame consejos para fotos", "cómo mejorar en fotografía", "técnicas fotográficas", "foto", "fotos", "fotografias", "fotografia"],
    "viajes": ["destinos turísticos", "consejos de viaje", "recomendaciones de lugares", "viaje", "viajes"],
    "gastronomía_internacional": ["platillos internacionales", "cocina mundial", "comidas de otros países"],
    "voluntariado": ["cómo ser voluntario", "proyectos de voluntariado", "dónde hacer voluntariado","voluntario","voluntarios"],
    "peliculas_clásicas": ["películas clásicas", "película clásica", "mejores películas clásicas", "recomendaciones de cine clásico"],
    "astronomía": ["qué es la astronomía","astronomía", "dame datos astronómicos", "información sobre el espacio"],
    "videojuegos": ["videojuegos recomendados","videojuegos", "mejores juegos", "nuevos videojuegos"],
    "meditación": ["consejos para meditar","meditar", "meditacion", "qué es la meditación", "cómo empezar a meditar"],
    "fotografía_nocturna": ["cómo tomar fotos nocturnas", "consejos para fotos de noche", "fotografía en la oscuridad"],
    "ciencias_sociales": ["qué son las ciencias sociales", "cuáles son las ciencias sociales", "tema sobre ciencias sociales"],
    "ecología_urbana": ["qué es la ecología urbana", "cómo mejorar la ciudad", "proyectos ecológicos urbanos"],
    "arte_moderno": ["qué es el arte moderno", "movimientos artísticos modernos", "artistas de arte moderno"],
    "diseño_gráfico": ["qué es el diseño gráfico", "herramientas de diseño gráfico", "consejos de diseño gráfico"],
    "idiomas_extranjeros": ["cómo aprender un idioma", "mejores métodos para aprender idiomas", "idiomas más fáciles de aprender"],
    "medicina": ["novedades en medicina", "información médica", "temas de salud y bienestar"],
    "psicología": ["qué es la psicología", "técnicas psicológicas", "temas sobre salud mental"],
    "emprendimiento": ["consejos para emprendedores", "cómo iniciar un negocio", "ideas de emprendimiento"],
    "politica": ["hablame de política", "información sobre política", "temas políticos actuales"],
    "historia_mundial": ["hablame de la historia mundial", "acontecimientos históricos", "grandes eventos históricos"],
    "fotografía_de_retrato": ["cómo hacer retratos", "consejos para fotografía de retrato", "técnicas para fotos de personas"],
    "derechos_humanos": ["qué son los derechos humanos", "información sobre derechos humanos", "defensa de derechos humanos"],
    "cultura_popular": ["qué es la cultura popular", "ejemplos de cultura popular", "fenómenos de la cultura popular"],
    "salud_mental": ["cómo cuidar la salud mental", "técnicas para mejorar tu salud mental", "consejos de salud mental"],
    "cultura_indigena": ["háblame de las culturas indígenas", "tradiciones indígenas", "lenguas indígenas"],
    "sostenibilidad": ["qué es la sostenibilidad", "proyectos sostenibles", "cómo vivir de manera sostenible"],
    "derechos_lgbtq": ["qué son los derechos LGBTQ", "información sobre derechos LGBTQ", "temas sobre la comunidad LGBTQ"],
    "ciencia_ficción": ["libros de ciencia ficción", "películas de ciencia ficción", "recomendaciones de ciencia ficción"],
    "historia_arte": ["historia del arte", "movimientos artísticos", "principales artistas de la historia del arte"],
    "espacio_tiempo": ["qué es el espacio-tiempo", "teoría del espacio-tiempo", "concepto de espacio-tiempo"],
    "cultura_europea": ["qué es la cultura europea", "diferencias culturales en Europa", "tradiciones en Europa"],
    "cultura_asiática": ["tradiciones asiáticas", "qué es la cultura asiática", "países de Asia"],
    "museos_virtuales": ["qué son los museos virtuales", "recomendaciones de museos virtuales", "museos en línea"],
    "filosofía": ["qué es la filosofía", "grandes filósofos", "filosofía contemporánea"],
    "inteligencia_artificial": ["qué es la inteligencia artificial", "cómo funciona la IA", "novedades sobre IA"],
    "feminismo": ["qué es el feminismo", "historia del feminismo", "temas feministas"],
    "historia_de_mexico": ["háblame de la historia de México", "personajes históricos de México", "eventos históricos en México"],
    "espiritualidad": ["qué es la espiritualidad", "consejos espirituales", "meditación y espiritualidad"],
    "astronomía_celeste": ["cómo observar las estrellas", "constelaciones populares", "novedades astronómicas"],
    "tecnologías_verdes": ["qué son las tecnologías verdes","tecnologías verdes", "tecnología verde", "tecnologías para el medio ambiente", "proyectos tecnológicos verdes"],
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
    "viaje_familiar": ["qué actividades hacer en Hidalgo con niños", "destinos familiares en Hidalgo", "lugares para visitar en Hidalgo con la familia","viaje familiar"]
}

respuestas = {
    "saludo": "¡Hola! ¿Cómo puedo ayudarte hoy?",
    "como_estas": "Estoy bien, gracias",
    "despedida": "¡Hasta luego! Cuídate.",
    "clima": "Parece un buen día, pero no puedo consultar el clima real 😅.",
    "ayuda": "Estoy aquí para ayudarte. ¿Qué necesitas?",
    "agradecimiento": "¡De nada! Para eso estoy 😊",
    "presentación": "Soy un chatbot diseñado para ayudarte a resolver tus dudas. ¿En qué puedo asistirte?",
    "hora": "Lo siento, no puedo decirte la hora, pero seguro que la puedes ver en tu dispositivo.",
    "broma": "¿Por qué el libro de matemáticas se deprimió? Porque tenía demasiados problemas 😄.",
    "información": "Estoy aquí para proporcionarte información sobre lo que necesites. ¿Sobre qué te gustaría saber más?",
    "feedback": "Gracias por tu comentario. Si hay algo que no te gusta, estoy dispuesto a mejorar. ¿Qué te gustaría cambiar?",
    "ubicación": "Soy un chatbot virtual, no tengo una ubicación física, pero siempre estaré disponible para ayudarte.",
    "recomendación": "Si estás buscando algo interesante, te recomiendo investigar más sobre tecnología o algún tema que te apasione.",
    "historia": "La historia de Hidalgo es rica en cultura minera y con una fuerte influencia indígena. Es conocido por sus eventos históricos y su herencia prehispánica.",
    "cultura": "La cultura de Hidalgo es un reflejo de su diversidad, con tradiciones otomíes, huastecas y mestizas, con una vibrante música y danzas folclóricas.",
    "gastronomia": "La barbacoa, los pastes y el mixiote son solo algunos de los platillos típicos que puedes probar en Hidalgo.",
    "transportes": "Puedes viajar en autobús desde diversas partes del país o por carretera, especialmente a través de la carretera Pachuca-Ciudad de México.",
    "educación": "El sistema educativo en Hidalgo es variado, con numerosas universidades y centros educativos, tanto públicos como privados.",
    "turismo": "Hidalgo es famoso por sus Pueblos Mágicos, como Huasca de Ocampo, Mineral del Chico y Real del Monte, perfectos para el ecoturismo y aventura.",
    "deportes": "El fútbol, el ciclismo y el ecoturismo son algunos de los deportes populares en Hidalgo, además de las actividades de montaña como el senderismo.",
    "música": "La música de Hidalgo es muy diversa, abarcando géneros como la música tradicional huasteca, la danza folklórica y los corridos norteños.",
    "libros": "Recomiendo 'Los hombres del maíz' de Miguel Ángel Asturias, o si te interesan las novelas históricas, 'La casa de los espíritus' de Isabel Allende.",
    "tecnología": "Hidalgo está avanzando en el campo tecnológico, con varios centros de investigación y empresas dedicadas a la innovación en tecnología ambiental.",
    "salud": "En Hidalgo, la salud es una prioridad, con hospitales y centros de salud que brindan atención a la comunidad en diversas áreas.",
    "seguridad": "La seguridad en Hidalgo ha mejorado en los últimos años, especialmente en las áreas turísticas, pero siempre es recomendable estar alerta en cualquier viaje.",
    "medio_ambiente": "Hidalgo promueve la conservación del medio ambiente con varios proyectos de ecoturismo y sostenibilidad, incluidos los parques naturales y balnearios.",
    "festividades": "Algunas de las festividades más importantes son la Feria de San Francisco en Pachuca y el Festival Internacional del Paste en Real del Monte.",
    "economía": "La economía de Hidalgo está centrada en la minería, la agricultura y el turismo, con un enfoque creciente en la sostenibilidad.",
    "arte": "El arte en Hidalgo incluye artesanías en barro, textiles y bordados de la región, además de arte contemporáneo expuesto en museos locales.",
    "científicos": "Hidalgo ha dado lugar a importantes científicos, especialmente en el área de la minería y las ciencias ambientales.",
    "infraestructura": "La infraestructura en Hidalgo incluye modernas carreteras, líneas de autobús y recientemente un sistema de conexión de fibra óptica en algunas regiones.",
    "ecología": "El cuidado del medio ambiente es fundamental en Hidalgo, con políticas públicas para conservar sus bosques, montañas y cuerpos de agua.",
    "idiomas": "En Hidalgo se hablan principalmente español y algunas lenguas indígenas, como el otomí y el nahuatl.",
    "literatura": "Te recomiendo leer a Gabriel García Márquez y su obra 'Cien años de soledad' o a Julio Cortázar con 'Rayuela'. Son clásicos de la literatura latinoamericana.",
    "cine": "Te sugiero ver 'La lista de Schindler', una obra maestra de Spielberg, o algo más reciente como 'Parasite' de Bong Joon-ho.",
    "teatro": "Si estás buscando algo interesante, 'Hamlet' de Shakespeare es un clásico. También puedes probar con obras contemporáneas como 'La Casa de Bernarda Alba' de Lorca.",
    "fotografía": "Para mejorar en fotografía, te recomiendo estudiar la regla de los tercios y practicar con diferentes tipos de luz y sombras.",
    "viajes": "Si buscas un destino único, te sugiero visitar Kyoto en Japón o las Islas Maldivas. Ambos ofrecen paisajes espectaculares.",
    "gastronomía_internacional": "Puedes probar la pizza en Italia, los tacos en México, o la sushi en Japón. Cada país tiene su especialidad culinaria.",
    "voluntariado": "Hay muchas organizaciones donde puedes ser voluntario, como Médicos Sin Fronteras o Cruz Roja. Busca proyectos locales que te interesen.",
    "peliculas_clásicas": "Algunas películas clásicas recomendadas son 'Casablanca', 'Lo que el viento se llevó' y 'El Padrino'. Todas son esenciales para los amantes del cine.",
    "astronomía": "La astronomía es fascinante. Puedes comenzar observando las constelaciones y aprendiendo sobre los planetas del sistema solar.",
    "videojuegos": "Algunos videojuegos recomendados son 'The Witcher 3', 'The Last of Us' y 'Minecraft'. Cada uno tiene una experiencia única.",
    "meditación": "La meditación te ayuda a reducir el estrés. Comienza con 10 minutos al día y concéntrate en tu respiración para mejorar tu enfoque.",
    "fotografía_nocturna": "Para la fotografía nocturna, ajusta la apertura de tu cámara a un valor bajo, utiliza un trípode y no olvides un enfoque manual.",
    "ciencias_sociales": "Las ciencias sociales exploran cómo las sociedades funcionan. Puedes estudiar temas como la sociología, la antropología o la psicología.",
    "ecología_urbana": "La ecología urbana busca hacer nuestras ciudades más verdes, con parques, jardines urbanos y edificios sostenibles.",
    "arte_moderno": "El arte moderno abarca movimientos como el cubismo, el surrealismo y el expresionismo abstracto. Artistas como Picasso y Dali son fundamentales.",
    "diseño_gráfico": "Para el diseño gráfico, herramientas como Adobe Illustrator y Photoshop son esenciales. Además, practicar la tipografía y los colores es clave.",
    "idiomas_extranjeros": "Te recomiendo aprender inglés, francés o italiano, ya que son idiomas útiles y tienen una gran cantidad de recursos para aprender.",
    "medicina": "La medicina está en constante evolución. Si te interesa un área específica, como la cirugía o la medicina preventiva, hay muchos avances importantes.",
    "psicología": "La psicología estudia el comportamiento humano. Hay diversas ramas, como la psicología clínica, la educativa y la social.",
    "emprendimiento": "Si estás empezando como emprendedor, investiga sobre el mercado y haz un plan de negocios sólido para aumentar tus posibilidades de éxito.",
    "politica": "La política influye en nuestras vidas de muchas maneras. Si te interesa, puedes investigar sobre el sistema político de tu país o los partidos políticos.",
    "historia_mundial": "La historia mundial está llena de eventos cruciales, como las dos guerras mundiales, la Revolución Francesa y la caída del Muro de Berlín.",
    "fotografía_de_retrato": "Para hacer retratos exitosos, asegúrate de usar luz suave y un fondo neutro. El enfoque en los ojos siempre es esencial.",
    "derechos_humanos": "Los derechos humanos son fundamentales para todos, incluyendo el derecho a la educación, a la salud y a la igualdad ante la ley.",
    "cultura_popular": "La cultura popular se refiere a los elementos culturales que son ampliamente conocidos y consumidos por la mayoría de la gente, como la música pop y las películas.",
    "salud_mental": "Es importante cuidar tu salud mental. Puedes practicar la meditación, hacer ejercicio y hablar con profesionales si es necesario.",
    "cultura_indigena": "Las culturas indígenas en México y otras partes del mundo tienen tradiciones ricas que incluyen música, danzas y lenguas propias.",
    "sostenibilidad": "La sostenibilidad es clave para nuestro futuro. Intenta reducir tu huella ecológica, reciclar y consumir productos responsables.",
    "derechos_lgbtq": "Los derechos LGBTQ incluyen la lucha por la igualdad en el matrimonio, la adopción y la no discriminación. Es importante defenderlos.",
    "ciencia_ficción": "Algunos libros y películas de ciencia ficción recomendados son 'Dune' de Frank Herbert y 'Blade Runner'.",
    "hidalgo": "Hidalgo es un estado de México conocido por su rica historia, belleza natural y cultura. Destacan sus pueblos mágicos, como Real del Monte y Huasca de Ocampo, y su gastronomía.",
    "la_huasteca": "La Huasteca es una región cultural que abarca varias entidades federativas, incluida Hidalgo. Es famosa por su biodiversidad, paisajes impresionantes y tradiciones indígenas.",
    "sierra_alta": "La Sierra Alta es una región montañosa en Hidalgo, conocida por su clima fresco y sus paisajes de bosques y cañones. Es un excelente destino para ecoturismo.",
    "sierra_baja": "La Sierra Baja se caracteriza por sus paisajes semiáridos, donde se encuentran comunidades rurales. Su biodiversidad es notable, aunque su clima es más cálido.",
    "sierra_gorda": "La Sierra Gorda es una región montañosa rica en flora y fauna. Es famosa por su biodiversidad, incluyendo especies endémicas y áreas protegidas como la Reserva de la Biosfera de la Sierra Gorda.",
    "sierra_oriental": "La Sierra Oriental de Hidalgo está formada por montañas y valles que ofrecen hermosos paisajes. Su clima es variado, con zonas templadas y cálidas, y una gran biodiversidad.",
    "valle_de_tulancingo": "El Valle de Tulancingo es una región agrícola de Hidalgo, conocida por su producción de hortalizas y cereales. Además, es famoso por su cercanía a sitios arqueológicos y su clima templado.",
    "cuenca_minera": "La Cuenca Minera de Hidalgo es una región que ha sido histórica por su extracción de minerales, especialmente plata. Aún conserva vestigios de su actividad minera y su rica historia industrial.",
    "altiplano_pulquero": "El Altiplano Pulquero es una región de Hidalgo conocida por su producción tradicional de pulque, bebida prehispánica. Además, es una zona con hermosos paisajes y comunidades dedicadas a la agricultura.",
    "cuenca_de_mexico": "La Cuenca de México es una extensa depresión geográfica que abarca el Valle de México, una de las áreas urbanas más grandes del mundo. Históricamente fue el centro del Imperio Mexica.",
    "el_mezquital": "El Mezquital es una región en Hidalgo que abarca zonas áridas y semiáridas, con una flora típica del desierto. A pesar de su clima, es hogar de comunidades indígenas que mantienen sus tradiciones.",
    "quiero_viajar": "¡Qué emocionante! Hidalgo tiene muchos lugares increíbles para visitar. ¿Te interesa más el ecoturismo, la historia o la cultura? Puedo recomendarte algunos destinos.",
    "mejor_epoca_para_viajar": "La mejor época para visitar Hidalgo es de octubre a abril, cuando el clima es más templado y puedes disfrutar de las actividades al aire libre.",
    "consejos_de_viaje": "Mi consejo es que lleves ropa cómoda para caminar, especialmente si vas a visitar los Pueblos Mágicos. También lleva protector solar y agua, y no olvides reservar con anticipación para los lugares más populares.",
    "transporte_en_hidalgo": "En Hidalgo, puedes moverte en autobuses, taxis y transportes locales. Para distancias más largas, te recomiendo alquilar un auto o tomar un autobús de línea. También hay rutas de transporte entre los principales destinos turísticos.",
    "hospedaje_en_hidalgo": "Hidalgo ofrece una variedad de hospedajes, desde cabañas en la naturaleza hasta hoteles boutique en las principales ciudades. Puedes encontrar opciones en Pachuca, Huasca de Ocampo o Mineral del Chico.",
    "actividades_en_hidalgo": "En Hidalgo puedes disfrutar de actividades como senderismo en la Sierra Alta, explorar los Pueblos Mágicos como Real del Monte, visitar balnearios como Grutas Tolantongo o conocer los sitios arqueológicos de Tula.",
    "viaje_seguro": "Es importante que sigas las recomendaciones de seguridad local. Evita caminar por zonas deshabitadas durante la noche y siempre ten a mano los números de emergencia. Hidalgo es generalmente seguro, pero siempre es bueno estar preparado.",
    "documentos_para_viajar": "Para viajar dentro de México, no necesitas pasaporte si eres mexicano, pero sí tu identificación oficial. Si eres extranjero, asegúrate de tener tu visa o pasaporte vigente para ingresar al país.",
    "presupuesto_viaje": "El presupuesto depende de las actividades que quieras realizar y el tipo de hospedaje que elijas. Un viaje económico a Hidalgo puede costar alrededor de 2000-3000 MXN por un fin de semana, mientras que si buscas más comodidades, el presupuesto podría subir.",
    "viaje_familiar": "Hidalgo tiene muchas actividades ideales para familias. Puedes disfrutar de paseos en la naturaleza, explorar museos interactivos en Pachuca, o disfrutar de balnearios como Grutas Tolantongo. ¡Hay opciones para todos los gustos!"
}

# Función para limpiar texto (normalización adicional)
def limpiar_texto(texto):
    # Convertir a minúsculas
    texto = texto.lower()
    # Eliminar acentos
    texto = unidecode.unidecode(texto)
    # Tokenización
    tokens = word_tokenize(texto)
    # Eliminar stopwords y signos de puntuación
    stop_words = set(stopwords.words('spanish'))
    punctuation = set(string.punctuation)
    tokens_limpios = [lemmatizer.lemmatize(palabra) for palabra in tokens if palabra.isalpha() and palabra not in stop_words and palabra not in punctuation]
    return tokens_limpios

# Función para detectar la intención
def detectar_intencion(texto_usuario):
    tokens = limpiar_texto(texto_usuario)
    for intencion, palabras_clave in intents.items():
        for palabra in palabras_clave:
            if palabra in tokens:
                return intencion
    return "desconocido"

# Función para responder
def responder(texto_usuario):
    intencion = detectar_intencion(texto_usuario)
    return respuestas.get(intencion, "Lo siento, no entendí lo que quisiste decir.")

# Chat loop
print("Chatbot: ¡Hola! Escribe 'salir' para terminar.")
while True:
    entrada = input("Tú: ")
    if entrada.lower() == "salir":
        print("Chatbot: ¡Hasta pronto!")
        break
    respuesta = responder(entrada)
    print(f"Chatbot: {respuesta}")
