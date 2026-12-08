import ctypes
from datetime import date

#Formata texto
def formatar_nome_janela(texto):    
    #Quebra em array
    array = texto.split()

    #remover todos "-"
    array = [x for x in array if "-" not in x]
    
    data = str(date.today())     
         
    #Retorna todo nome e entrega é adiciona data atual         
    return ("-".join(array).lower() + "-" + data).lower()   


#Coleta nome da janela ativa
def coleta_nome_janela_ativa():
    
    #Coleta Informação de qual tela esta ativa no momento
    tela = ctypes.windll.user32.GetForegroundWindow()
    tamanho = ctypes.windll.user32.GetWindowTextLengthW(tela)
    texto = ctypes.create_unicode_buffer(tamanho + 1)

    ctypes.windll.user32.GetWindowTextW(tela, texto, tamanho + 1)       

    return formatar_nome_janela(texto.value) 

