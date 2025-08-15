import pygame
import random


class Projetil:
    def __init__(self, x, y, cor):
        self.largura = 5
        self.altura = 10
        self.cor = cor
        self.rect = pygame.Rect(x - self.largura // 2, y, self.largura, self.altura)
        self.velocidade = -10

    def mover(self):
        self.rect.y += self.velocidade

    def desenhar(self, superficie):
        pygame.draw.rect(superficie, self.cor, self.rect)


class Asteroide:
    def __init__(self, largura_tela, altura_tela, cor):
        self.raio = 20
        self.cor = cor
        self.rect = pygame.Rect(0, 0, self.raio * 2, self.raio * 2)
        self.rect.x = random.randrange(largura_tela - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.velocidade = random.randrange(1, 8)

    def mover(self):
        self.rect.y += self.velocidade

    def desenhar(self, superficie):
        pygame.draw.circle(superficie, self.cor, self.rect.center, self.raio)


class Nave:
    def __init__(self, largura_tela, altura_tela, cor=(255, 255, 255), velocidade=5):
        self.largura = 50
        self.altura = 50
        self.cor = cor
        self.rect = pygame.Rect(0, 0, self.largura, self.altura)
        self.rect.centerx = largura_tela // 2
        self.rect.bottom = altura_tela - 10
        self.velocidade = velocidade
        self.largura_tela = largura_tela

    def mover(self):
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidade
        if teclas[pygame.K_RIGHT] and self.rect.right < self.largura_tela:
            self.rect.x += self.velocidade

    def atirar(self, cor_projetil):
        return Projetil(self.rect.centerx, self.rect.top, cor_projetil)

    def desenhar(self, superficie):
        pontos_triangulo = [
            (self.rect.centerx, self.rect.top),
            (self.rect.left, self.rect.bottom),
            (self.rect.right, self.rect.bottom)
        ]
        pygame.draw.polygon(superficie, self.cor, pontos_triangulo)
