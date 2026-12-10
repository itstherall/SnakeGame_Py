from settings import ALTURA, LARGURA, tamanho_quadrado


class Snake:
    def __init__(self):
        # Posição inicial da cabeça
        self.sx = LARGURA // 2
        self.sy = ALTURA // 2

        # Tamanho de cada segmento
        self.tamanho = tamanho_quadrado

        # Direção inicial (parada)
        self.velocidade_x = 0
        self.velocidade_y = 0

        # Corpo da cobrinha
        self.corpo = [[self.sx, self.sy]]

        # Comprimento inicial
        self.comprimento = 1



    def change_direction(self, velocidade_x, velocidade_y):
        # Impede que a cobra inverta diretamente a direção
        if (velocidade_x == -self.velocidade_x and
            velocidade_y == -self.velocidade_y):
            return

        self.velocidade_x = velocidade_x
        self.velocidade_y = velocidade_y

    def move(self):
        # Atualiza a posição da cabeça
        self.sx += self.velocidade_x
        self.sy += self.velocidade_y

        # Adiciona a nova posição ao corpo
        self.corpo.append([self.sx, self.sy])

        # Remove a cauda quando ultrapassa o comprimento
        if len(self.corpo) > self.comprimento:
            del self.corpo[0]

    def grow(self):
        self.comprimento += 1

    def collided_with_self(self):
        # Verifica se a cabeça atingiu alguma parte do corpo
        return self.corpo[-1] in self.corpo[:-1]
