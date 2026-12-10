import random

from settings import LARGURA, ALTURA, tamanho_quadrado


class Food:
    def __init__(self):
        self.fx = 0
        self.fy = 0

        self.generate_food(LARGURA, ALTURA, tamanho_quadrado)

    def generate_food(self, largura, altura, tamanho_quadrado):
        self.fx = random.randrange(0, largura, tamanho_quadrado)
        self.fy = random.randrange(0, altura, tamanho_quadrado)