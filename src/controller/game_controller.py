import pygame

class game_controller:
    
    def __init__(self, game, view):
        self.game = game
        self.view = view
        self.relogio = pygame.time.Clock()
        self.rodando = True

    def handle_events(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self.game.snake.change_direction(0, -self.game.snake.tamanho)

                elif evento.key == pygame.K_DOWN:
                    self.game.snake.change_direction(0, self.game.snake.tamanho)

                elif evento.key == pygame.K_LEFT:
                    self.game.snake.change_direction(-self.game.snake.tamanho, 0)

                elif evento.key == pygame.K_RIGHT:
                    self.game.snake.change_direction(self.game.snake.tamanho, 0)

    def run(self):
        while self.rodando:
            self.handle_events()

            if not self.game.game_over:
                self.game.update_game()

            self.view.render()
            pygame.display.update()
            self.relogio.tick(7)

        pygame.quit()