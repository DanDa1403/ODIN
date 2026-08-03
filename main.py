"""
ODIN v0.1 - Primera Version
Un asistente muy simple que responde segun palabras clave

Esta version usa funciones basicas

"""

import datetime

def responder_saludo(mensaje=None):
    return "Hola, soy ODIN. ¿En qué puedo ayudarte?"



def responder_hora(mensaje=None):
    hora_actual = datetime.datetime.now().strftime("%H:%M:%S")
    return f"Son las {hora_actual}."


def responder_clima(mensaje=None):
    return "Hoy no tengo acceso al clima real todavía, pero seguro hace buen día."

listado_recordatorios = []
def responder_recordatorio(mensaje):
    recordatorio = mensaje.split("recuerdame")[1].strip()
    if not recordatorio:
        return "No especificaste qué recordarte."
    listado_recordatorios.append(recordatorio)
    return f"Listo te voy a recordar {recordatorio}"

def responder_lista_recordatorios(mensaje=None):
    if not listado_recordatorios:
        return "No tienes recordatorios pendientes."
    return "Tus recordatorios son: " + ", ".join(listado_recordatorios)

def responder_despedida(mensaje=None):
    return "Nos vemos , que tengas un buen dia"


def procesar_mensaje(mensaje):
    mensaje_normalizado = mensaje.lower()
    palabras = []
    palabras_clave ={
        "hola": responder_saludo,
        "saludo": responder_saludo,
        "hora": responder_hora,
        "clima": responder_clima,
        "recuerdame": responder_recordatorio,
        "recordatorios": responder_lista_recordatorios

    }
    for palabra_clave, funcion in palabras_clave.items():
        if palabra_clave in mensaje_normalizado:
            palabras.append(funcion(mensaje_normalizado))

    if mensaje_normalizado in ("salir", "adiós", "chau"):
        palabras.append(responder_despedida(mensaje_normalizado))
    return " ".join(palabras) if palabras else "Todavia no se responder a eso, pero estoy aprendiendo"



def main():
    print("=== ODIN v0.1 ===")
    print("Escribe 'salir' para terminar\n")



    conversando = True
    while conversando:
        mensaje_usuario = input("Tú: ")

        respuesta = procesar_mensaje(mensaje_usuario)
        print(f"ODIN: {respuesta}")


        if mensaje_usuario.lower() in ("salir", "adiós", "chau"):
            conversando = False

if __name__ == "__main__":
    main()