#Nombres: 
# Irma Saori Hernández Salas 221144843
# Paul Isaac "Kandy" Reyes Campos 22103171
# Ashley Fernanda Ruelas Quevedo 226150833
# Materia: Programación I

import random  # librería estándar: sirve para revolver las preguntas

# pygame es solo para la interfaz del juego). Si no está instalado,
# el juego usa un menú de texto
try:
    import pygame
except ImportError:
    pygame = None


def dibujar_texto(texto, fuente, color, superficie, x, y):
    """Dibuja un texto centrado en la posición (x, y) de la ventana de pygame."""
    objeto_texto = fuente.render(texto, True, color)
    rectangulo_texto = objeto_texto.get_rect()
    rectangulo_texto.center = (x, y)
    superficie.blit(objeto_texto, rectangulo_texto)


def menu_consola():
    """Menú de texto de respaldo. Regresa True si el jugador elige JUGAR."""
    print("¡Bienvenido a Otra Trivia de Five Nights at Freddy's!")
    print("1) JUGAR")
    print("2) SALIR")
    opcion = pedir_opcion(1, 2)
    return opcion == 1


def mostrar_menu():
    """Muestra el menú con pygame. Regresa True si presionan JUGAR y False si presionan SALIR."""
    if pygame is None:
        return menu_consola()

    pygame.init()
    pantalla = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("FNaF Trivia")

    ejecutando = True
    jugar = False
    FONDO = (30, 30, 60)
    BOTON = (255, 0, 0)
    HOVER = (255, 130, 220)
    BLANCO = (255, 255, 255)

    fuente = pygame.font.SysFont("comic sans ms", 16)
    fuente_grande = pygame.font.SysFont("comic sans ms", 28)

    rect_jugar = pygame.Rect(300, 400, 200, 50)
    rect_salir = pygame.Rect(300, 470, 200, 50)

    reloj = pygame.time.Clock()

    while ejecutando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if rect_salir.collidepoint(evento.pos):
                    ejecutando = False
                if rect_jugar.collidepoint(evento.pos):
                    jugar = True
                    ejecutando = False

        pantalla.fill(FONDO)
        dibujar_texto("¡Bienvenido a Otra Trivia de Five Nights at Freddy's!", fuente_grande, BLANCO, pantalla, 400, 50)
        dibujar_texto("Presiona el botón de JUGAR para comenzar", fuente, BLANCO, pantalla, 400, 275)
        dibujar_texto("(Las preguntas se responden en la terminal)", fuente, BLANCO, pantalla, 400, 320)

        # Botón para JUGAR
        if rect_jugar.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(pantalla, HOVER, rect_jugar)
        else:
            pygame.draw.rect(pantalla, BOTON, rect_jugar)
        dibujar_texto("JUGAR", fuente_grande, BLANCO, pantalla, 400, 425)

        # Botón para SALIR
        if rect_salir.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(pantalla, HOVER, rect_salir)
        else:
            pygame.draw.rect(pantalla, BOTON, rect_salir)
        dibujar_texto("SALIR", fuente_grande, BLANCO, pantalla, 400, 495)

        pygame.display.flip()
        reloj.tick(60)

    pygame.quit()
    return jugar


def crear_preguntas():
    """Regresa la LISTA de preguntas. Cada pregunta es una lista:
    [texto, [opción 1, opción 2, opción 3, opción 4], número de la opción correcta]."""
    preguntas = [
        ["¿Quien es el antagonista principal de la saga original?",
         ["The Mimic", "Henry Emily", "William Afton", "Michael Afton"], 3],
        ["¿Cómo se llama el restaurante del primer juego?",
         ["Freddy Fazbear's Pizza", "Chuck E. Cheese", "Foxy's Pirate Cove", "Fazbear Burgers"], 1],
        ["¿Que animatrónico ocasionó la mordida de 1983?",
         ["Puppet", "Foxy", "Spring Bonnie", "Fredbear"], 4],
        ["¿cual de estos nombres corresponde a un niño del Missing Children Incident?",
         ["Laura", "Angel", "Susie", "Saori"], 3],
        ["¿En que año estimado murió William Afton?",
         ["1990", "1991", "1992", "1993"], 4],
    ]
    return preguntas


def crear_tablero():
    """Regresa la MATRIZ (2 filas x 3 columnas) que muestra el progreso.
    Las primeras 5 casillas son las preguntas y la última [S] es la salida."""
    tablero = [["[ ]", "[ ]", "[ ]"],
               ["[ ]", "[ ]", "[S]"]]
    return tablero


def mostrar_tablero(tablero):
    """Imprime la matriz recorriéndola con dos ciclos for anidados."""
    print("Tu progreso:")
    for fila in tablero:
        linea = ""
        for casilla in fila:
            linea = linea + casilla + " "
        print(linea)


def marcar_tablero(tablero, numero_pregunta, simbolo):
    """Pone el símbolo ([O] o [X]) en la casilla de la pregunta indicada y regresa el tablero."""
    fila = numero_pregunta // 3        # preguntas 0, 1, 2 -> fila 0 ; 3, 4 -> fila 1
    columna = numero_pregunta % 3      # posición dentro de la fila
    tablero[fila][columna] = simbolo
    return tablero


def pedir_opcion(minimo, maximo):
    """Pide un número entre minimo y maximo. Repite hasta que el usuario escriba algo válido.
    Valida: texto vacío, letras y números fuera de rango. Regresa el número como int."""
    while True:
        texto = input("Tu respuesta (" + str(minimo) + " a " + str(maximo) + "): ").strip()
        if texto == "":
            print("No escribiste nada. Intenta otra vez.")
            continue
        if not texto.isdigit():
            print("Solo se permiten números. Intenta otra vez.")
            continue
        numero = int(texto)
        if numero < minimo or numero > maximo:
            print("Ese número no es una opción. Elige entre", minimo, "y", maximo)
            continue
        break
    return numero


def revisar_respuesta(respuesta, correcta):
    """Regresa True si la respuesta del jugador es la correcta y False si no."""
    return respuesta == correcta


def calcular_rango(puntaje):
    """Regresa un título de texto según el puntaje final (máximo 50)."""
    #en esta parte recurrí a Kandy, ella me explicó ya que esto en el examen no lo entendí pero Kandy intentó explicarme y mas o menos pude entender. -Saori
    if puntaje == 50:
        rango = "Guardia Nocturno Legendario"
    elif puntaje >= 30:
        rango = "Guardia Experimentado"
    else:
        rango = "Guardia Novato"
    return rango


def mostrar_reglas():
    """Muestra las reglas en la terminal y, si pygame está instalado, también en una ventana."""
    reglas = [
        "Son 5 preguntas sobre Five Nights at Freddy's.",
        "Cada respuesta correcta suma 10 puntos.",
        "Empiezas con 3 vidas. Cada error te quita una vida.",
        "GANAS si terminas las 5 preguntas con al menos 1 vida.",
        "PIERDES si te quedas sin vidas.",
        "Responde escribiendo el NÚMERO de la opción en la terminal.",
    ]

    # Parte 1: reglas en la terminal (recorremos la lista con for)
    print()
    print("========== REGLAS ==========")
    for regla in reglas:
        print("- " + regla)
    print("============================")
    print()

    # Si no hay pygame, terminamos aquí
    if pygame is None:
        return

    # Parte 2: reglas en la ventana de pygame
    pygame.init()
    ventana = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("FNaF Trivia - Reglas")

    FONDO = (30, 30, 60)
    BOTON = (255, 0, 0)
    HOVER = (255, 130, 220)
    BLANCO = (255, 255, 255)

    fuente = pygame.font.SysFont("comic sans ms", 18)
    fuente_grande = pygame.font.SysFont("comic sans ms", 28)

    rect_continuar = pygame.Rect(300, 480, 200, 50)
    reloj = pygame.time.Clock()
    viendo = True

    while viendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                viendo = False
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if rect_continuar.collidepoint(evento.pos):
                    viendo = False

        ventana.fill(FONDO)
        dibujar_texto("REGLAS DEL JUEGO", fuente_grande, BLANCO, ventana, 400, 60)

        for i in range(len(reglas)):
            dibujar_texto("- " + reglas[i], fuente, BLANCO, ventana, 400, 150 + i * 50)

        # Botón CONTINUAR
        if rect_continuar.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(ventana, HOVER, rect_continuar)
        else:
            pygame.draw.rect(ventana, BOTON, rect_continuar)
        dibujar_texto("CONTINUAR", fuente_grande, BLANCO, ventana, 400, 505)

        pygame.display.flip()
        reloj.tick(60)

    pygame.quit()


def jugar_partida(preguntas):
    """Ciclo principal de UNA partida. Regresa (puntaje, vidas) al terminar."""
    vidas = 3
    puntaje = 0
    numero = 0
    tablero = crear_tablero()

    lista = preguntas[:]       # copia de la lista para no modificar la original
    random.shuffle(lista)      # revuelve el orden de las preguntas

    while numero < len(lista) and vidas > 0:
        pregunta = lista[numero]
        texto = pregunta[0]
        opciones = pregunta[1]
        correcta = pregunta[2]

        print("=" * 40)
        print("Pregunta", numero + 1, "de", len(lista))
        print("Vidas:", vidas, "| Puntaje:", puntaje)
        mostrar_tablero(tablero)
        print()
        print(texto)
        for i in range(len(opciones)):
            print(i + 1, ")", opciones[i])

        respuesta = pedir_opcion(1, len(opciones))

        if revisar_respuesta(respuesta, correcta):
            print("¡Correcto! +10 puntos")
            puntaje = puntaje + 10
            tablero = marcar_tablero(tablero, numero, "[O]")
        else:
            print("Incorrecto. La respuesta era:", opciones[correcta - 1])
            vidas = vidas - 1
            tablero = marcar_tablero(tablero, numero, "[X]")

        numero = numero + 1

    print("=" * 40)
    mostrar_tablero(tablero)
    return puntaje, vidas


def mostrar_final(puntaje, vidas):
    """Imprime si el jugador ganó o perdió, su puntaje y su rango."""
    print()
    if vidas > 0:
        print("¡SOBREVIVISTE LA NOCHE! ¡GANASTE!")
    else:
        print("Los animatrónicos te atraparon... PERDISTE.")
    print("Puntaje final:", puntaje, "de 50")
    print("Rango:", calcular_rango(puntaje))


def mostrar_final_perfecto():
    """Imprime el final especial que solo aparece al obtener el puntaje máximo resp."""
    print()
    print("========== FINAL ESPECIAL ==========")
    print("¡Respondiste las 5 preguntas sin fallar ni una!")
    print("Al pasar la noche, el guardia ya no necesita volver a trabajar,")
    print("así que no tendrás que repetir la trivia.")
    print("Poco después, Freddy Fazbear's Pizza cierra por falta de personal.")
    print("====================================")
    print("FIN")


def preguntar_jugar_otra_vez():
    """Pregunta si quieren jugar de nuevo. Regresa True (sí) o False (no)."""
    while True:
        respuesta = input("¿Quieres jugar otra vez? (s/n): ").strip().lower()
        if respuesta == "s" or respuesta == "si":
            return True
        elif respuesta == "n" or respuesta == "no":
            return False
        else:
            print("Escribe 's' para sí o 'n' para no.")


def main():
    """Función principal: organiza todo el programa."""
    preguntas = crear_preguntas()

    if not mostrar_menu():
        print("¡Hasta luego!")
        return

    mostrar_reglas()

    jugando = True
    while jugando:
        puntaje, vidas = jugar_partida(preguntas)
        mostrar_final(puntaje, vidas)
        if puntaje == 50:
            mostrar_final_perfecto()   # final especial: ya no hay que jugar otra vez, cuenta como final bueno.
            jugando = False
        else:
            jugando = preguntar_jugar_otra_vez()

    print("Gracias por jugar. ¡Hasta la próxima!")


main()
