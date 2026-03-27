from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# =========================================
# DATOS DEL CHATBOT
# =========================================
NOMBRE_BOT = "TennisBot 🎾"
NOMBRE_ALUMNOS = "Angel Aguilar y Raymond Estrada"
MENU = (
    f"*Menú Principal - {NOMBRE_BOT}*\n\n"
    "1️⃣ Ranking actual\n"
    "2️⃣ Torneo pasado\n"
    "3️⃣ Torneo actual\n"
    "4️⃣ Ayuda\n"
    "5️⃣ Salir\n\n"
    "_Responde con el número de tu opción._"
)
TOP_ACTUAL = (
    "1. Carlos Alcaraz (🇪🇸) - 13,550 pts \n"
    "2. Jannik Sinner (🇮🇹) - 11,400 pts \n"
    "3. Novak Djokovic (🇷🇸) - 5,370 pts\n\n"
    "Mas información aqui → https://www.atptour.com/es/rankings/singles"
)
TORNEO_PASADO = (
    "El BNP Paribas Open 2026 (Indian Wells) concluyó el domingo 15 de marzo de 2026 con los siguientes resultados principales: \n"
    "Campeón Masculino (ATP): Jannik Sinner se coronó campeón tras vencer a Daniil Medvedev con un marcador de 7-6(6), 7-6(4). \n" 
    "Con este triunfo, el italiano logró su primer título en este torneo e igualó récords históricos de Novak Djokovic y Roger Federer al completar una colección específica de títulos Masters 1000 en pista dura."
)
TORNEO_ACTUAL = "El Miami Open 2026 se encuentra actualmente en curso y se disputa del 15 al 29 de marzo en el  Hard Rock Stadium."
AYUDA = (
    "*¿Cómo usar TennisBot?* 🎾\n\n"
    "Puedes escribir el *número* de la opción o palabras clave:\n\n"
    "• _top_ → Ver ranking actual\n"
    "• _pasado_ → Último torneo\n"
    "• _actual_ → Torneo en curso\n"
    "• _menu_ → Ver opciones\n"
    "• _salir_ → Terminar\n\n"
    "También puedes escribir con tus propias palabras 😊"
)
FOOTER = "\n\n↩️ Escribe *menu* para ver más opciones."

# =========================================
# FUNCIÓN PARA GENERAR RESPUESTAS
# =========================================
def responder_mensaje(mensaje: str) -> str:
    texto = mensaje.lower().strip()

    if texto in ["hola", "buenas", "buenos dias", "buenas tardes", "buenas noches", "hi", "hey"]:
        return (
            f"¡Hola! Soy *{NOMBRE_BOT}* 🤖\n"
            f"Desarrollado por {NOMBRE_ALUMNOS}.\n\n"
            "Te ayudo con información sobre Tennis. 🎾\n\n"
            f"{MENU}"
        )

    elif texto in ["menu", "menú", "opciones", "inicio", "volver"]:
        return MENU

    elif texto == "4" or any(p in texto for p in ["ayuda", "help", "?"]):
        return AYUDA

    elif texto == "1" or any(p in texto for p in ["top", "ranking", "jugadores", "mejores"]):
        return f"🏆 *TOP 3 RANKING ATP*\n\n{TOP_ACTUAL}{FOOTER}"
 
    elif texto == "2" or any(p in texto for p in ["pasado", "anterior", "último", "ultimo"]):
        return f"📅 *TORNEO PASADO*\n\n{TORNEO_PASADO}{FOOTER}"

    elif texto == "3" or any(p in texto for p in ["actual", "ahora", "corriente", "en curso"]):
        return f"🎾 *TORNEO ACTUAL*\n\n{TORNEO_ACTUAL}{FOOTER}"

    elif texto == "5" or texto in ["salir", "adios", "adiós", "bye", "hasta luego", "chao"]:
        return "¡Hasta luego! Gracias por usar TennisBot 🎾👋\nEnvia un texto cuando me necesites."

    elif "gracias" in texto:
        return f"De nada, con gusto. 😊{FOOTER}"

    else:
        return (
            "No entendí tu mensaje 🤔\n\n"
            "Intenta con palabras como:\n"
            "• *top* o *ranking*\n"
            "• *actual* o *pasado*\n"
            "• *ayuda*\n\n"
            f"{MENU}"
        )

# =========================================
# WEBHOOK DE TWILIO / WHATSAPP
# =========================================
@app.route("/webhook", methods=["POST"])
def webhook():
    mensaje_entrante = request.values.get("Body", "")
    numero_remitente = request.values.get("From", "")

    print(f"Mensaje recibido de {numero_remitente}: {mensaje_entrante}")

    respuesta_texto = responder_mensaje(mensaje_entrante)

    respuesta = MessagingResponse()
    respuesta.message(respuesta_texto)

    return str(respuesta)

# =========================================
# PRUEBA LOCAL
# =========================================
@app.route("/", methods=["GET"])
def inicio():
    return "Chatbot escolar activo."

# =========================================
# EJECUCIÓN PRINCIPAL
# =========================================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)