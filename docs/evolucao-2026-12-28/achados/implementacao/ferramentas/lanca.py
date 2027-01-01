"""lanca.py <renpy.py> <argumentos>: abre o Ren'Py de teste no Desktop 1 do Windows, sem tomar o foco.

Cada processo só pode mover as próprias janelas, por isso isto roda dentro do processo do jogo.
RW_TELA=2 manda para o Desktop 2; RW_TELA=0 abre onde a pessoa estiver."""
import os, sys, threading, time

def vigia(indice):
    import ctypes, uuid, winreg
    from ctypes import wintypes as w
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\VirtualDesktops") as k:
            ids = winreg.QueryValueEx(k, "VirtualDesktopIDs")[0]
        alvo = ids[16 * indice:16 * indice + 16]
        if len(alvo) < 16 or len(ids) < 32:
            return
        ole, user = ctypes.WinDLL("ole32"), ctypes.WinDLL("user32")
        guid = lambda s: (ctypes.c_ubyte * 16)(*uuid.UUID(s).bytes_le)
        ole.CoInitializeEx(None, 0)
        p = ctypes.c_void_p()
        if ole.CoCreateInstance(guid("aa509086-5ca9-4c25-8f95-589d3c07b48a"), None, 23,
                                guid("a5cd92ff-29be-454c-8d04-d82879fb3f1b"), ctypes.byref(p)):
            return
        tabela = ctypes.cast(ctypes.cast(p, ctypes.POINTER(ctypes.c_void_p))[0], ctypes.POINTER(ctypes.c_void_p))
        mover = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, w.HWND, ctypes.c_void_p)(tabela[5])
        destino = (ctypes.c_ubyte * 16)(*alvo)
        meu, prontas = os.getpid(), set()
        tipo = ctypes.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)
        classe = ctypes.create_unicode_buffer(64)
        @tipo
        def cada(h, _):
            dono = w.DWORD()
            user.GetWindowThreadProcessId(w.HWND(h), ctypes.byref(dono))
            if dono.value == meu and h not in prontas:
                user.GetClassNameW(w.HWND(h), classe, 64)
                if classe.value == "SDL_app" and mover(p, h, destino) == 0:
                    prontas.add(h)
            return True
        # Procura rápido na abertura; depois, só para o caso de o motor recriar a janela.
        fim = time.time() + 60
        while True:
            user.EnumWindows(cada, 0)
            time.sleep(0.01 if time.time() < fim and not prontas else 0.5)
    except Exception as erro:
        print("lanca.py: janela fica onde abrir:", erro, file=sys.stderr)

if __name__ == "__main__":
    sys.argv = sys.argv[1:]
    sys.path[0] = os.path.dirname(os.path.abspath(sys.argv[0]))
    if sys.platform == "win32":
        # Abaixo do normal: o que a pessoa estiver usando passa na frente.
        import ctypes
        ctypes.WinDLL("kernel32").SetPriorityClass(ctypes.c_void_p(-1), 0x4000)
    tela = os.environ.get("RW_TELA", "1")
    if tela != "0":
        os.environ.setdefault("SDL_WINDOW_NO_ACTIVATION_WHEN_SHOWN", "1")
        threading.Thread(target=vigia, args=(int(tela) - 1,), daemon=True).start()
    __file__ = os.path.abspath(sys.argv[0])
    with open(__file__, "rb") as f:
        exec(compile(f.read(), __file__, "exec"), globals())
