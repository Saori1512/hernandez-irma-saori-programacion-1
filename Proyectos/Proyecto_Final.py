import pygame
pygame.init()

pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mi primer juego")

ejecutando = True
FONDO = (30,30,60)
BOTON = (255, 0, 0)
HOVER = (255, 130, 220)
BLANCO = (255, 255, 255)

fuente = pygame.font.SysFont("comic sans ms", 16)
fuente_grande = pygame.font.SysFont("comic sans ms", 28)

def dibujar_texto(texto, fuente, color, superficie, x, y):
    objeto_texto = fuente.render(texto, True, color)
    rectangulo_texto = objeto_texto.get_rect()
    rectangulo_texto.center = (x, y)
    superficie.blit(objeto_texto, rectangulo_texto)



while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    pantalla.fill(FONDO)
    dibujar_texto("¡Bienvenido a Otra Trivia de Five Nights at Freddy's!", fuente_grande, BLANCO, pantalla, 400, 50)
    dibujar_texto("JUGAR", fuente, BLANCO, pantalla, 400, 410)
    dibujar_boton = pygame.Rect(300, 400, 200, 50)
    if dibujar_boton.collidepoint(pygame.mouse.get_pos()):
        pygame.draw.rect(pantalla, HOVER, dibujar_boton)
    else:
        pygame.draw.rect(pantalla, BOTON, dibujar_boton)
    dibujar_texto("Presiona el botón de JUGAR para comenzar", fuente, BLANCO, pantalla, 400, 275)
    pygame.display.flip()
pygame.quit()
