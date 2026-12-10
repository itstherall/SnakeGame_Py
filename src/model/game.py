from model.food import Food
from model.snake import Snake
from settings import *


class Game:
    def __init__(self):

        # Instanciando a cobra
        self.snake = Snake()

        # Instanciando a comida
        self.food = Food()

        # Pontuação e estado do jogo
        self.score = 0
        self.game_over = False

    def check_food_collision(self):
        if (self.snake.sx == self.food.fx and
                self.snake.sy == self.food.fy):

            self.snake.grow()
            self.score += 1
            self.food.generate_food(LARGURA, ALTURA, tamanho_quadrado)

    def check_wall_collision(self):
        if (self.snake.sx >= LARGURA or
                self.snake.sx < 0 or
                self.snake.sy >= ALTURA or
                self.snake.sy < 0):

            self.game_over = True

    def check_self_collision(self):
        if self.snake.collided_with_self():
            self.game_over = True

    def update_game(self):
        if self.game_over:
            return

        self.snake.move()
        self.check_wall_collision()
        self.check_self_collision()

        if not self.game_over:
            self.check_food_collision()