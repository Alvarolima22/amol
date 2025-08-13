import pygame
from settings import *

class Fundo(pygame.sprite.Sprite):
    """Sprite de fundo, recebe uma surface e posição inicial."""
    def __init__(self, posicao, surface, grupos):
        super().__init__(grupos)
        self.image = surface
        self.rect = self.image.get_rect(topleft=posicao)


class AllSprites(pygame.sprite.Group):
    """Grupo de sprites que suporta câmera/deslocamento."""
    def __init__(self):
        super().__init__()
        self.display_surface = pygame.display.get_surface()
        self.deslocamento = pygame.Vector2()

    def draw(self, alvo_posicao):
        """
        Desenha todos os sprites aplicando o deslocamento da câmera.
        :param alvo_posicao: posição central (geralmente do jogador) usada para a câmera.
        """
        # Calcula deslocamento da câmera
        self.deslocamento.x = -(alvo_posicao[0] - largura_tela / 2)
        self.deslocamento.y = -(alvo_posicao[1] - altura_tela / 2)

        # Desenha cada sprite na tela ajustando pelo deslocamento
        for sprite in self.sprites():
            pos_relativa = pygame.Vector2(sprite.rect.topleft) + self.deslocamento
            self.display_surface.blit(sprite.image, pos_relativa)
