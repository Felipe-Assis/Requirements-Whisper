## This file contains options that can be changed to customize your game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't uncomment
## them. Lines beginning with a single '#' mark are commented-out code, and you
## may want to uncomment them when appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default window
## title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("The Requirements Whisperer")


## Determines if the title given above is shown on the main menu screen. Set
## this to False to hide the title.

define gui.show_name = True


## The version of the game.

define config.version = "1.8.2"
define config.window_title = "The Requirements Whisperer · " + config.version

## Migração 8.5.3: preserva o comportamento de render do 8.3.7 EXPLICITAMENTE
## (não depender do parse de config.version pelos shims de compat do 00compat.rpy).
define config.zoom_zaxis = False           # 8.5 default = True (zoom passa a afetar o eixo Z)
define config.old_show_expression = True   # mantém o `show expression` legado usado nas cenas


## Text that is placed on the game's about screen. Place the text between the
## triple-quotes, and leave a blank line between paragraphs.

define gui.about = _p("""
""")


## A short name for the game used for executables and directories in the built
## distribution. This must be ASCII-only, and must not contain spaces, colons,
## or semicolons.

define build.name = "TheRequirementsWhisperer"


## Sounds and music ############################################################

## These three variables control, among other things, which mixers are shown
## to the player by default. Setting one of these to False will hide the
## appropriate mixer.

define config.has_sound = True
define config.has_music = True
define config.has_voice = True


define config.sample_sound = "audio/local/sfx/plate_place.wav"
define config.sample_voice = "audio/local/voice/developer_requirements/certo.wav"


## Uncomment the following line to set an audio file that will be played while
## the player is at the main menu. This file will continue playing into the
## game, until it is stopped or another file is played.

# define config.main_menu_music = "main-menu-theme.ogg"


## Transitions #################################################################
##
## These variables set transitions that are used when certain events occur.
## Each variable should be set to a transition, or None to indicate that no
## transition should be used.

## Entering or exiting the game menu.

define config.enter_transition = dissolve
define config.exit_transition = dissolve


## Between screens of the game menu.

define config.intra_transition = dissolve


## A transition that is used after a game has been loaded.

define config.after_load_transition = None


## Used when entering the main menu after the game has ended.

define config.end_game_transition = None


## A variable to set the transition used when the game starts does not exist.
## Instead, use a with statement after showing the initial scene.


## Window management ###########################################################
##
## This controls when the dialogue window is displayed. If "show", it is always
## displayed. If "hide", it is only displayed when dialogue is present. If
## "auto", the window is hidden before scene statements and shown again once
## dialogue is displayed.
##
## After the game has started, this can be changed with the "window show",
## "window hide", and "window auto" statements.

define config.window = "auto"


## Transitions used to show and hide the dialogue window

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults #########################################################

## Controls the default text speed. The default, 0, is infinite, while any other
## number is the number of characters per second to type out.

default preferences.text_cps = 0


## The default auto-forward delay. Larger numbers lead to longer waits, with 0
## to 30 being the valid range.

default preferences.afm_time = 15


## Save directory ##############################################################
##
## Controls the platform-specific place Ren'Py will place the save files for
## this game. The save files will be placed in:
##
## Windows: %APPDATA\RenPy\<config.save_directory>
##
## Macintosh: $HOME/Library/RenPy/<config.save_directory>
##
## Linux: $HOME/.renpy/<config.save_directory>
##
## This generally should not be changed, and if it is, should always be a
## literal string, not an expression.

define config.save_directory = "TheRequirementsWhisperer-1751340603"


## Icon ########################################################################
##
## The icon displayed on the taskbar or dock.

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution files.

init python:

    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base directory,
    ## with and without a leading /. If multiple patterns match, the first is
    ## used.
    ##
    ## In a pattern:
    ##
    ## / is the directory separator.
    ##
    ## * matches all characters, except the directory separator.
    ##
    ## ** matches all characters, including the directory separator.
    ##
    ## For example, "*.txt" matches txt files in the base directory, "game/
    ## **.ogg" matches ogg files in the game directory or any of its
    ## subdirectories, and "**.psd" matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**/.env', None)
    build.classify('**/.env.*', None)
    build.classify('game/**.md', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    # Testes no motor, documentação, ferramentas e saídas locais não vão no
    # pacote do jogador.
    build.classify('game/tests/**', None)
    build.classify('docs/**', None)
    build.classify('tools/**', None)
    build.classify('dist/**', None)
    build.classify('.test-saves/**', None)
    # A cópia canônica também contém capturas e anotações do autor na raiz.
    # O pacote do jogador usa os assets de game/ e seu próprio executável.
    build.classify('*.png', None)
    build.classify('*.md', None)
    build.classify('project.json', None)
    build.classify('Jogar.cmd', None)

    # Originais guardados que o jogo não abre. A segunda "Stay Focused" é a mesma gravação, e legacy_sfx
    # (audio_local.json) toca a primeira. Os efeitos antigos também têm troca lá: quem pergunta se um deles
    # existe usa rw_audio_filename antes, como intermissao.rpy. tools/test_pacote_sem_sobras.py confere.
    build.classify('game/audio/home_dreamy-Ian-Post-Closer.ogg', None)
    build.classify('game/audio/music/office_focused_2*', None)
    build.classify('game/audio/effects/**', None)
    build.classify('game/images/_deprecated/**', None)

    ## To archive files, classify them as 'archive'.

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## Files matching documentation patterns are duplicated in a mac app build,
    ## so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('*.txt')


## Missing-image safety net ####################################################
##
## Degrades any remaining missing image into a visible placeholder instead of
## crashing the game.

init python:
    import base64

    # O callback precisa devolver um image manipulator (o motor chama .load()
    # nele); um Text quebrava toda imagem ausente, inclusive na tela de
    # Preferências, cujo tema não traz os estados check/radio/selected.
    _PNG_TRANSPARENTE = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAAC0lEQVR4nGNgAAIAAAUAAXpeqz8AAAAASUVORK5CYII=")

    def _img_ausente(fn):
        renpy.log("imagem ausente: %s" % fn)
        if fn == "_missing_image.png":
            # O próprio marcador falhou (ex.: arquivo aberto na predição):
            # devolver ele de novo entraria em recursão sem fim.
            return None
        if fn.startswith("gui/"):
            # Estado de botão/barra sem arquivo no tema: nada no lugar.
            return im.Data(_PNG_TRANSPARENTE, "transparente.png")
        # Arte ainda não entregue: o marcador padrão do Ren'Py, visível.
        return im.Image("_missing_image.png")
    config.missing_image_callback = _img_ausente


## A Google Play license key is required to perform in-app purchases. It can be
## found in the Google Play developer console, under "Monetize" > "Monetization
## Setup" > "Licensing".

# define build.google_play_key = "..."


## The username and project name associated with an itch.io project, separated
## by a slash.

# define build.itch_project = "renpytom/test-project"

# Sem placa de vídeo utilizável, o Ren'Py desenha por software, e reduzir ou girar uma imagem pode ler uma linha
# além do fim dela e derrubar o jogo. As superfícies que o motor cria têm margem para isso; as texturas carregadas,
# não. Aqui elas passam a ter. Ver docs/APRENDIZADOS.md.
init python hide:
    import renpy.display.swdraw as swdraw

    carregar = swdraw.SWDraw.load_texture

    def textura_com_margem(self, surf, transient=False, properties={}):
        return swdraw.copy_surface(carregar(self, surf, transient, properties))

    swdraw.SWDraw.load_texture = textura_com_margem
