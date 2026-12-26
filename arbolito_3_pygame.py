import pygame, math
from random import choice, randint, uniform

pygame.init()
ventana = pygame.display.set_mode((700, 700))
COLORES = ["#fbbf24", "#f472b6", "#38bdf8", "#f87171", "#c4b5fd"]

# 1. Pino: 9000 agujas verdes sobre un fondo de noche
fondo = pygame.Surface((700, 700))
fondo.fill("#0b1020")
pygame.draw.rect(fondo, "#7c4a21", (328, 580, 44, 80))
luces = []
for i in range(9000):
    k = i / 9000
    ancho = 235 * k * (0.6 + 0.4 * (k * 4 % 1)) + 4
    x, y = 350 + uniform(-ancho, ancho), 105 + 490 * k
    verde = (15, randint(70, 190), randint(50, 90))
    pygame.draw.line(fondo, verde, (x, y), (x * 1.1 - 35, y + 16), 2)
    if uniform(0, 1) < 0.011 * k:    # más luces donde es más ancho
        luces.append((x, y, choice(COLORES), uniform(0, 6)))
nieve = [[randint(0, 700), randint(0, 700), uniform(1, 3)]
         for _ in range(160)]

def brillar(x, y, color, r):
    for n in range(8, 0, -1):        # halo: círculos que se suman
        c = pygame.Color(color).lerp("black", 0.92)
        s = pygame.Surface((r * n / 2, r * n / 2))
        pygame.draw.circle(s, c, (r * n / 4, r * n / 4), r * n / 4)
        ventana.blit(s, s.get_rect(center=(x, y)), special_flags=1)
    pygame.draw.circle(ventana, color, (x, y), r / 2)

reloj, t, activo = pygame.time.Clock(), 0, True
while activo:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: activo = False
        if e.type == pygame.MOUSEBUTTONDOWN:   # clic = nueva luz
            luces.append((*e.pos, choice(COLORES), t))
    ventana.blit(fondo, (0, 0))
    for x, y, color, fase in luces:
        brillar(x, y, color, 12 + 5 * math.sin(t * 3 + fase))
    brillar(350, 100, "#fde047", 34 + 4 * math.sin(t * 2))
    for copo in nieve:
        copo[1] = (copo[1] + copo[2]) % 700
        pygame.draw.circle(ventana, "white", copo[:2], copo[2])
    pygame.display.flip()
    t += reloj.tick(60) / 1000
pygame.quit()
