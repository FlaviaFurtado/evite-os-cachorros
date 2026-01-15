import pygame
import os

class Jogador:
    def __init__(self, x_inicial, y_inicial):
        # imagem
        self.imagem = pygame.image.load(
            os.path.join("assets", "cat.png")
        ).convert_alpha()

        self.imagem = pygame.transform.scale(self.imagem, (50, 50))

        # tamanho
        self.largura = self.imagem.get_width()
        self.altura = self.imagem.get_height()

        # posição
        self.x = x_inicial
        self.y = y_inicial

        # movimento
        self.vel = 7

    def mover(self, largura_tela):
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            self.x -= self.vel
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            self.x += self.vel

        # limites da tela
        self.x = max(0, min(self.x, largura_tela - self.largura))

    def desenhar(self, tela):
        tela.blit(self.imagem, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.largura, self.altura)
