import pygame
import random

from entidades import Asteroide, Nave
from constantes import LARGURA_TELA, ALTURA_TELA, PRETO, BRANCO, VERMELHO

# 1. Configurações Iniciais
# ======================================================================================================================

pygame.init()

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Nave")

clock = pygame.time.Clock()


# 2. Lógica do Jogo Principal
# ======================================================================================================================

def loop_jogo():
    """Função principal do jogo."""

    # Criando uma nave personalizada
    nave = Nave(LARGURA_TELA, ALTURA_TELA, cor=(0, 0, 255), velocidade=10)

    asteroides = []
    projeteis = []

    pontuacao = 0
    wave = 1  # fase/onda atual

    # Cria a primeira onda com 1 asteroide
    for _ in range(wave):
        asteroides.append(Asteroide(LARGURA_TELA, ALTURA_TELA, BRANCO))
    rodando = True

    while rodando:
        clock.tick(60)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    projeteis.append(nave.atirar(VERMELHO))

        nave.mover()

        # Sistema simples de ondas: quando não houver mais asteroides,
        # cria uma nova onda com quantidade crescente bsdeado no wave atual
        if len(asteroides) == 0:
            wave += 1
            for _ in range(wave):
                asteroides.append(Asteroide(LARGURA_TELA, ALTURA_TELA, BRANCO))

        # mover todos os asteroides em uma linha (map)
        list(map(lambda a: a.mover(), asteroides))

        # mover todos os projeteis em uma linha (map)
        list(map(lambda p: p.mover(), projeteis))

        # manter apenas asteroides dentro da tela (filter)
        asteroides = list(filter(lambda a: a.rect.top <= ALTURA_TELA, asteroides))

        # manter apenas projeteis dentro da tela (filter)
        projeteis = list(filter(lambda p: p.rect.bottom >= 0, projeteis))

        for asteroide in asteroides:
            if nave.rect.colliderect(asteroide.rect):
                print(f"Colisão! Sua pontuação final é: {pontuacao}")
                rodando = False

        for projetil in projeteis[:]:
            for asteroide in asteroides[:]:
                if projetil.rect.colliderect(asteroide.rect):
                    projeteis.remove(projetil)
                    asteroides.remove(asteroide)
                    pontuacao += 1
                    break

        # 3. Desenho na Tela - Passando 'tela' para cada objeto
        # --------------------------------------------------------------------------------------------------------------
        tela.fill(PRETO)

        nave.desenhar(tela)

        for asteroide in asteroides:
            asteroide.desenhar(tela)

        for projetil in projeteis:
            projetil.desenhar(tela)

        fonte = pygame.font.Font(None, 36)
        texto_pontuacao = fonte.render(f"Pontos: {pontuacao}", True, BRANCO)
        tela.blit(texto_pontuacao, (10, 10))

        texto_wave = fonte.render(f"Fase: {wave}", True, BRANCO)
        tela.blit(texto_wave, (10, 45))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    loop_jogo()