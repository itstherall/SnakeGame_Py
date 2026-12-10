import pygame

from settings import tamanho_quadrado, branco, preto, verde, vermelho


class GameView:
    def __init__(self, tela, game):
        self.tela = tela
        self.game = game

    def background(self):
        self.tela.fill(preto)

    def draw_snake(self):
        for segmento in self.game.snake.corpo:
            pygame.draw.rect(
                self.tela,
                branco,
                [segmento[0], segmento[1], tamanho_quadrado, tamanho_quadrado]
            )

    def draw_food(self):
        pygame.draw.rect(
            self.tela,
            verde,
            [
                self.game.food.fx,
                self.game.food.fy,
                tamanho_quadrado,
                tamanho_quadrado
            ]
        )

    def draw_score(self):
        fonte = pygame.font.SysFont("Helvetica", 35)
        texto = fonte.render(
            "Pontos: " + str(self.game.score),
            True,
            vermelho
        )
        self.tela.blit(texto, [1, 1])

    def draw_game_over(self):
        fonte = pygame.font.SysFont("Helvetica", 60, bold=True)
        texto = fonte.render("GAME OVER", True, vermelho)

        # Centralizar o texto na tela
        texto_x = (self.tela.get_width() - texto.get_width()) // 2
        texto_y = (self.tela.get_height() - texto.get_height()) // 2

        self.tela.blit(texto, (texto_x, texto_y))

    def render(self):
        self.background()
        self.draw_snake()
        self.draw_food()
        self.draw_score()

        if self.game.game_over:
            self.draw_game_over()