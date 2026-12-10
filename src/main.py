# configurações iniciais
import pygame
import random


pygame.init()

pygame.display.set_caption("Jogo da Cobrinha") #titulo da janela
largura, altura = 1200, 800
tela = pygame.display.set_mode((largura, altura)) #passando tamanho da janela
relogio = pygame.time.Clock() #criar o relogio do jogo


#cores
preto = (0, 0, 0)
branco = (255, 255, 255)
vermelho = (255, 0, 0)
verde = (0, 255, 0)
azul = (0, 0, 255)

#Parametros da cobrinha
tamanho_quadrado = 20
velocidade_atualizacao = 7


def gerar_comida():
    comida_x = round(random.randrange(0, largura - tamanho_quadrado, tamanho_quadrado)/20.0)*20.0
    comida_y = round(random.randrange(0, altura - tamanho_quadrado, tamanho_quadrado)/20.0)*20.0
    return comida_x, comida_y

def desenhar_comida(tamanho, comida_x, comida_y):
    pygame.draw.rect(tela, verde, [comida_x, comida_y, tamanho, tamanho]) 

def desenhar_cobra(tamanho, pixels_cobra):
    for pixel in pixels_cobra:
        pygame.draw.rect(tela, branco, [pixel[0], pixel[1], tamanho, tamanho])  

def desenhar_pontuacao(pontuacao):
    fonte = pygame.font.SysFont("Helvetica", 35)
    texto = fonte.render("Pontos: " + str(pontuacao), True, vermelho)
    tela.blit(texto, [1, 1])


def selecionar_velocidade(tecla):
    if tecla == pygame.K_LEFT:
        velocidade_cobra_x = -tamanho_quadrado
        velocidade_cobra_y = 0
    elif tecla == pygame.K_RIGHT:
        velocidade_cobra_x = tamanho_quadrado
        velocidade_cobra_y = 0
    elif tecla == pygame.K_UP:
        velocidade_cobra_x = 0
        velocidade_cobra_y = -tamanho_quadrado
    elif tecla == pygame.K_DOWN:
        velocidade_cobra_x = 0
        velocidade_cobra_y = tamanho_quadrado
    else: 
        return None, None
                
    return velocidade_cobra_x, velocidade_cobra_y

    
def rodar_jogo():
    fim_jogo = False

    # variaveis iniciais da cobrinha
    x_cobra = largura // 2
    y_cobra = altura // 2
    
    velocidade_cobra_x = 0
    velocidade_cobra_y = 0

    tamnaho_cobra = 1
    pixels_cobra = []

    #COMIDA
    comida_x, comida_y = gerar_comida()
    

    while not fim_jogo:
        # Desenha tela para começar a interagir
        tela.fill(preto)

        # Cada vez que o usuario clica em alguma coisa q interage o event pega(escuta):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            elif evento.type == pygame.KEYDOWN:
                velocidade_cobra_x, velocidade_cobra_y = selecionar_velocidade(evento.key)

    
        #desenha a comida
        desenhar_comida(tamanho_quadrado, comida_x, comida_y)

        #atualiza a posição da cobrinha
        if x_cobra >= largura or x_cobra < 0 or y_cobra >= altura or y_cobra < 0:
            fim_jogo = True


        x_cobra += velocidade_cobra_x
        y_cobra += velocidade_cobra_y

        #desenha a cobrinha
        pixels_cobra.append([x_cobra, y_cobra])  
        if len(pixels_cobra) > tamnaho_cobra:
            del pixels_cobra[0] 
        
        #regra para cada a cobrinha bata nela mesmo exceto para cabeça da cobra:
        for pixel in pixels_cobra[:-1]:
            if pixel == [x_cobra, y_cobra]:
                fim_jogo = True    

        desenhar_cobra(tamanho_quadrado, pixels_cobra)
        desenhar_pontuacao(tamnaho_cobra - 1)

        #desenha pontuacao


        #att da tela
        pygame.display.update()

        #criar uma nova comida quando a cobrinha comer a comida
        if x_cobra == comida_x and y_cobra == comida_y:
            tamnaho_cobra += 1
            comida_x, comida_y = gerar_comida()

        #fps
        relogio.tick(velocidade_atualizacao)

#inicia jogo
rodar_jogo()
pygame.quit()




# 1 - criar o loop infinito
# 2 - desenhar os objetos do jogo na tela
# 3 - tela, pontuação, cobrinha e comida
# criar a logica de terminar o jogo
# cobra bateu na parede 
# cobrar bateu nela mesma
# pegar interação do usuário > movimentação da cobrinha > comer comida > aumentar cobrinha > random another food
# fechou tela 
# movimentação da cobrinha