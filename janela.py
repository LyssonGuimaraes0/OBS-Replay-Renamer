import ctypes
from datetime import datetime


def formatar_nome_janela(texto):
    caracteres_invalidos = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']

    for caractere in caracteres_invalidos:
        texto = texto.replace(caractere, '')

    texto = texto.strip().replace(" ", "-").lower()

    # Formata data e horário
    data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    return f"{texto}-{data_hora}"


def coleta_nome_janela_ativa():
    user32 = ctypes.windll.user32

    #Coleta Informação de qual tela esta ativa no momento
    tela = user32.GetForegroundWindow()
    tamanho = user32.GetWindowTextLengthW(tela)
    texto = ctypes.create_unicode_buffer(tamanho + 1)

    user32.GetWindowTextW(tela, texto, tamanho + 1)

    return texto.value