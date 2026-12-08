import ctypes


# Formata o nome da janela
def formatar_nome_janela(texto):
    caracteres_invalidos = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']

    for caractere in caracteres_invalidos:
        texto = texto.replace(caractere, '')

    texto = texto.strip().replace(" ", "-").lower()

    # Evita hífens duplicados
    while "--" in texto:
        texto = texto.replace("--", "-")

    return texto.strip(" .-") or "replay"


# Coleta somente o título original da janela ativa
def coleta_nome_janela_ativa():
    user32 = ctypes.windll.user32

    tela = user32.GetForegroundWindow()
    tamanho = user32.GetWindowTextLengthW(tela)
    texto = ctypes.create_unicode_buffer(tamanho + 1)

    user32.GetWindowTextW(tela, texto, tamanho + 1)

    return texto.value