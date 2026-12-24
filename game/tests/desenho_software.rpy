# Sem placa de vídeo, o motor lia uma linha além do fim da imagem ao reduzir e girar (queda 0xc0000005).
# A correção em options.rpy dá margem às texturas do desenho por software; docs/APRENDIZADOS.md conta o caso.
init python:
    def rw_sw_textura(surf):
        import types
        import renpy.display.swdraw as swdraw
        return swdraw.SWDraw.load_texture(types.SimpleNamespace(screen=surf), surf)

    def rw_sw_amostra():
        import pygame_sdl2 as pygame
        surf = pygame.Surface((5, 3), pygame.SRCALPHA)
        surf.fill((200, 100, 50, 128))
        return surf

testsuite desenho_software:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase textura_tem_margem_e_a_mesma_imagem:
        $ renpy._rw_sw = rw_sw_textura(rw_sw_amostra())
        assert eval renpy._rw_sw.get_size() == (5, 3)
        assert eval renpy._rw_sw.get_offset() == (2, 2)
        assert eval tuple(renpy._rw_sw.get_at((4, 2))) == (200, 100, 50, 128)
        $ del renpy._rw_sw
