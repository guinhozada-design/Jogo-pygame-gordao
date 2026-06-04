import pygame
import random
import math
from recursos.funcoes import inicializarBancoDeDados, limpar_tela, escreverDados, maior_pontuador
from recursos.trabalho import calcular_nivel 

limpar_tela()
inicializarBancoDeDados()
nome_maior, maior_pontos, dataJogada, horaJogada = maior_pontuador()
pygame.init()

while True:
    nome = input("Nickname: ")
    if len(nome) > 0: 
        break
    else:
        print("Nome Inválido!")
        
tamanho = (1000,700)
pygame.display.set_caption("Iron Man de Pensamento Computacional")
icone  = pygame.image.load("bases/icone.png")
pygame.display.set_icon(icone)
relogio = pygame.time.Clock()
tela = pygame.display.set_mode( tamanho ) 
branco = (255, 255, 255)
preto = (0, 0, 0)

fundo = pygame.image.load("bases/background.jpg")
fundoDead = pygame.image.load("bases/backgroundDead.jpg")
fundoStart = pygame.image.load("bases/backgroundStart.jpg")

iron = pygame.image.load("bases/IronMan.png")
iron = pygame.transform.scale(iron, (116,51))
missel = pygame.image.load("bases/missile.png")
missel = pygame.transform.scale(missel, (125,25))
missileSound = pygame.mixer.Sound("bases/missile.wav")
explosaoSound = pygame.mixer.Sound("bases/explosao.wav")
pygame.mixer.music.load("bases/ironsound.mp3")
fonteMenu = pygame.font.SysFont("comicsans",18)

def boasVindas():
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit()
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                quit()
            elif evento.type == pygame.MOUSEBUTTONUP:
                if botaoIniciar.collidepoint(evento.pos):
                    jogar()

        tela.fill(preto)
        tela.blit(fundoStart, (0, 0))
        textoNome = fonteMenu.render(f"Bem-vindo, {nome}!", True, branco)
        tela.blit(textoNome, (400, 80))
        textoMecanica1 = fonteMenu.render("Use as setas CIMA e BAIXO para mover o personagem.", True, branco)
        textoMecanica2 = fonteMenu.render("Desvie dos misseis para sobreviver e acumular pontos.", True, branco)
        textoMecanica3 = fonteMenu.render("Quanto mais pontos, mais rapido ficam os misseis!", True, branco)
        tela.blit(textoMecanica1, (250, 200))
        tela.blit(textoMecanica2, (250, 230))
        tela.blit(textoMecanica3, (250, 260))

        if nome_maior:
            textoMelhor = fonteMenu.render(f"Melhor jogador: {nome_maior} - {maior_pontos} pontos - {dataJogada} as {horaJogada}", True, branco)
        else:
            textoMelhor = fonteMenu.render("Ainda nao ha pontuacoes registradas!", True, branco)
        tela.blit(textoMelhor, (250, 350))
        botaoIniciar = pygame.draw.rect(tela, branco, (400, 450, 200, 50), border_radius=15)
        textoIniciar = fonteMenu.render("Iniciar Partida", True, preto)
        tela.blit(textoIniciar, (430, 465))

        pygame.display.update()
        relogio.tick(60)

def jogar():
    fundoMov1 = 0
    fundoMov2 = 1129
    posicaoXPersona = 0
    posicaoYPersona = 60
    pausado = False
    movimentoXPersona  = 0
    movimentoYPersona  = 0
    velocidadeMovPersona = 5
    posicaoXMissel = 800
    posicaoYMissel = 100
    velocidadeMissel = 2
    pontos = 0
    pulso = 0
    nuvemX = random.randint(0, 900)
    nuvemY = random.randint(50, 300)
    nuvemVX = random.choice([-2, -1, 1, 2])
    nuvemVY = random.choice([-1, 1])
    pygame.mixer.Sound.play(missileSound)
    pygame.mixer.music.play(-1)
    dificuldade = 20
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit()
                movimentoXPersona = 0
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                quit() 
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_UP:
                movimentoYPersona = -velocidadeMovPersona
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_DOWN:
                movimentoYPersona = velocidadeMovPersona
            elif evento.type == pygame.KEYUP and evento.key == pygame.K_UP:
                movimentoYPersona = 0
            elif evento.type == pygame.KEYUP and evento.key == pygame.K_DOWN:
                movimentoYPersona = 0
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                pausado = not pausado
        if pausado:
            tela.fill(branco)
            tela.blit(fundo, (fundoMov1, 0))
            tela.blit(fundo, (fundoMov2, 0))
            tela.blit(iron, (posicaoXPersona, posicaoYPersona))
            textoPause = fonteMenu.render("PAUSE", True, preto)
            tela.blit(textoPause, (460, 330))
            pygame.display.update()
            relogio.tick(60)
            continue
    
        pulso += 0.05
        raio_sol = int(40 + 10 * math.sin(pulso))
        pygame.draw.circle(tela, (255, 220, 0), (950, 50), raio_sol)

        posicaoXPersona = posicaoXPersona + movimentoXPersona          
        posicaoYPersona = posicaoYPersona + movimentoYPersona            
        if posicaoXPersona < 0 :
            posicaoXPersona = 0
        elif posicaoXPersona > 1000:
            posicaoXPersona = 1000
        if posicaoYPersona < 0 :
            posicaoYPersona = 0
        elif posicaoYPersona > 700:
            posicaoYPersona = 700
            
            
        posicaoXMissel = posicaoXMissel - velocidadeMissel
        if posicaoXMissel < -125:
            pygame.mixer.Sound.play(missileSound)
            posicaoXMissel = 1000
            pontos = pontos + 1
            velocidadeMissel = velocidadeMissel + 1
            posicaoYMissel = random.randint(0,700)
                            
        tela.fill(branco)
        tela.blit(fundo, (fundoMov1,0) )
        tela.blit(fundo, (fundoMov2,0) )
        fundoMov1 -= 1
        fundoMov2 -= 1
        if fundoMov1 <= -1129:
            fundoMov1 = 1129
        elif fundoMov2 <= -1129:
            fundoMov2 = 1129
        
        
        tela.blit(iron, (posicaoXPersona,posicaoYPersona))
        tela.blit( missel, (posicaoXMissel, posicaoYMissel) )
        pulso += 0.05
        raio_sol = int(40 + 10 * math.sin(pulso))
        pygame.draw.circle(tela, (255, 220, 0), (950, 50), raio_sol)
        
        nuvemX += nuvemVX
        nuvemY += nuvemVY

        
        if nuvemX > 1050:
            nuvemX = -100
            nuvemY = random.randint(50, 300)
        elif nuvemX < -100:
            nuvemX = 1050
            nuvemY = random.randint(50, 300)
        if nuvemY > 350:
            nuvemVY = -1
        elif nuvemY < 50:
            nuvemVY = 1

        
        pygame.draw.circle(tela, (255, 255, 255), (int(nuvemX), int(nuvemY)), 30)
        pygame.draw.circle(tela, (255, 255, 255), (int(nuvemX) + 35, int(nuvemY) + 10), 22)
        pygame.draw.circle(tela, (255, 255, 255), (int(nuvemX) - 35, int(nuvemY) + 10), 22)

        texto = fonteMenu.render("Pontos: "+str(pontos), True, branco)
        tela.blit(texto, (700, 15))
        nivel = calcular_nivel(pontos)                                    
        textoNivel = fonteMenu.render("Nivel: "+nivel, True, branco)      
        tela.blit(textoNivel, (700, 35))
        texto = fonteMenu.render("Pontos: "+str(pontos), True, branco)
        tela.blit(texto, (700,15))
        textoPausa = fonteMenu.render("Press Space to Pause Game", True, branco)
        tela.blit(textoPausa, (10, 675))
        
            
        pixelsPersonaX = list(range(posicaoXPersona, posicaoXPersona+116))
        pixelsPersonaY = list(range(posicaoYPersona, posicaoYPersona+51))
        pixelsMisselX = list(range(posicaoXMissel, posicaoXMissel + 125))
        pixelsMisselY = list(range(posicaoYMissel, posicaoYMissel + 25))
        if  len( list( set(pixelsMisselY).intersection(set(pixelsPersonaY))) ) > dificuldade:
            if len( list( set(pixelsMisselX).intersection(set(pixelsPersonaX))   ) )  > dificuldade:
                escreverDados(nome, pontos)
                dead()
                
            else:
                print("Ainda Vivo, mas por pouco!")
        else:
            print("Ainda Vivo")
        
        
        pygame.display.update()
        relogio.tick(60)

def dead():
    pygame.mixer.music.stop()
    pygame.mixer.Sound.play(explosaoSound)
    larguraButtonStart = 150
    alturaButtonStart  = 40
    larguraButtonQuit = 150
    alturaButtonQuit  = 40
    while True:
        for evento in pygame.event.get():   
            if evento.type == pygame.QUIT:
                quit()
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                quit() 
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 140
                    alturaButtonStart  = 35
                if quitButton.collidepoint(evento.pos):
                    larguraButtonQuit = 140
                    alturaButtonQuit  = 35

                
            elif evento.type == pygame.MOUSEBUTTONUP:
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 150
                    alturaButtonStart  = 40
                    jogar()
                if quitButton.collidepoint(evento.pos):
                    
                    larguraButtonQuit = 150
                    alturaButtonQuit  = 40
                    quit()
            
        tela.fill(branco)
        tela.blit(fundoDead, (0,0))
        startButton = pygame.draw.rect(tela, branco, (10,10, larguraButtonStart, alturaButtonStart), border_radius=15)
        startTexto = fonteMenu.render("Iniciar Game", True, preto)
        tela.blit(startTexto, (25,12))
        
        quitButton = pygame.draw.rect(tela, branco, (10,60, larguraButtonQuit, alturaButtonQuit), border_radius=15)
        quitTexto = fonteMenu.render("Sair do Game", True, preto)
        tela.blit(quitTexto, (25,62))
        if nome_maior:
            textoMelhor = fonteMenu.render(f"Melhor jogador: {nome_maior} com {maior_pontos} pontos em {dataJogada} as {horaJogada}", True, branco)
            tela.blit(textoMelhor, (10, 650))
        else:
            textoMelhor = fonteMenu.render("Ainda nao ha pontuacoes registradas!", True, branco)
            tela.blit(textoMelhor, (10, 650))

        pygame.display.update()
        relogio.tick(60)



def start():
    larguraButtonStart = 150
    alturaButtonStart  = 40
    larguraButtonQuit = 150
    alturaButtonQuit  = 40
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                quit()
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                quit() 
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if startButton.collidepoint(evento.pos):
                    larguraButtonStart = 140
                    alturaButtonStart  = 35
                if quitButton.collidepoint(evento.pos):
                    larguraButtonQuit = 140
                    alturaButtonQuit  = 35

                
            elif evento.type == pygame.MOUSEBUTTONUP:
                # Verifica se o clique foi dentro do retângulo
                if startButton.collidepoint(evento.pos):
                    #pygame.mixer.music.play(-1)
                    larguraButtonStart = 150
                    alturaButtonStart  = 40
                    jogar()
                if quitButton.collidepoint(evento.pos):
                    #pygame.mixer.music.play(-1)
                    larguraButtonQuit = 150
                    alturaButtonQuit  = 40
                    quit()
            
        tela.fill(branco)
        tela.blit(fundoStart, (0,0))
        startButton = pygame.draw.rect(tela, branco, (10,10, larguraButtonStart, alturaButtonStart), border_radius=15)
        startTexto = fonteMenu.render("Iniciar Game", True, preto)
        tela.blit(startTexto, (25,12))
        
        quitButton = pygame.draw.rect(tela, branco, (10,60, larguraButtonQuit, alturaButtonQuit), border_radius=15)
        quitTexto = fonteMenu.render("Sair do Game", True, preto)
        tela.blit(quitTexto, (25,62))
        texto = fonteMenu.render(f"O Melhor - {nome_maior} - {maior_pontos} - { dataJogada} ", True, branco)
        tela.blit(texto, (480,15))
        

        pygame.display.update()
        relogio.tick(60)
           
boasVindas()