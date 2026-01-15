import pygame
import os
from jogador import Jogador
from inimigo import Inimigo

# estados
MENU = "menu"
JOGO = "jogo"
GAME_OVER = "game_over"

estado = MENU

pygame.init()

# fontes
fonte_titulo = pygame.font.SysFont(None, 64)
fonte_texto = pygame.font.SysFont(None, 40)

# tela
LARGURA = 800
ALTURA = 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Evite os Cachorros!")

# background
background = pygame.image.load(
    os.path.join("assets", "background.jpg")
).convert()
background = pygame.transform.scale(background, (LARGURA, ALTURA))

# clock
clock = pygame.time.Clock()
FPS = 60

# objetos
jogador = Jogador(LARGURA // 2, ALTURA - 80)
inimigo = Inimigo(LARGURA)

# funções de tela
def desenhar_menu():
    tela.blit(background, (0, 0))

    titulo = fonte_titulo.render("Evite os Cachorros!", True, (255, 255, 255))
    texto = fonte_texto.render("Pressione ENTER para jogar", True, (255, 255, 255))

    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 150))
    tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 300))


def desenhar_game_over():
    tela.blit(background, (0, 0))

    titulo = fonte_titulo.render("GAME OVER", True, (255, 50, 50))
    texto = fonte_texto.render(
        "Pressione ENTER para voltar ao menu",
        True,
        (255, 255, 255)
    )

    tela.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 180))
    tela.blit(texto, (LARGURA // 2 - texto.get_width() // 2, 300))


def resetar_jogo():
    global jogador, inimigo
    jogador = Jogador(LARGURA // 2, ALTURA - 80)
    inimigo = Inimigo(LARGURA)


# loop principal
rodando = True
while rodando:
    clock.tick(FPS)

    # eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

        if estado == MENU:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                resetar_jogo()
                estado = JOGO

        elif estado == GAME_OVER:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                estado = MENU

    # lógica + renderização
    if estado == MENU:
        desenhar_menu()

    elif estado == JOGO:
        jogador.mover(LARGURA)
        inimigo.mover(ALTURA)

        if jogador.get_rect().colliderect(inimigo.get_rect()):
            estado = GAME_OVER

        tela.blit(background, (0, 0))
        jogador.desenhar(tela)
        inimigo.desenhar(tela)

    elif estado == GAME_OVER:
        desenhar_game_over()

    pygame.display.update()

pygame.quit()