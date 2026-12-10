import pygame

from settings import LARGURA, ALTURA
from model.game import Game
from view.game_view import GameView
from controller.game_controller import game_controller


def main():
    pygame.init()

    pygame.display.set_caption("Jogo da Cobrinha")

    tela = pygame.display.set_mode((LARGURA, ALTURA))

    game = Game()
    view = GameView(tela, game)
    controller = game_controller(game, view)

    controller.run()


if __name__ == "__main__":
    main()