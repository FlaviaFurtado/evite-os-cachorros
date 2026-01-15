import pygame
import random
import os

class Inimigo:
    def __init__(self, largura_tela):
        # imagem
        self.imagem = pygame.image.load(
            os.path.join("assets", "dog.png")
        ).convert_alpha()

        self.imagem = pygame.transform.scale(self.imagem, (50, 50))

        # tamanho
        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        # posição inicial
        self.x = random.randint(0, largura_tela - self.largura)
        self.y = -self.altura

        # movimento
        self.vel = 6
        self.largura_tela = largura_tela

    def mover(self, altura_tela):
        self.y += self.vel
        if self.y > altura_tela:
            self.y = -self.altura
            self.x = random.randint(0, self.largura_tela - self.largura)

    def desenhar(self, tela):
        tela.blit(self.imagem, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.largura, self.altura)
