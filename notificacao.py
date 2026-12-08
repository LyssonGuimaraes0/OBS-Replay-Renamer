import tkinter as tk
import winsound

#Criar tela
def mostrar_popup(arquivo):

    janela = tk.Tk()
    janela.title("OBS Studio")
    janela.geometry("300x90")
    janela.resizable(False, False)
    janela.attributes("-topmost", True)

    tk.Label(
        janela,
        text="Replay salvo com sucesso!",
        font=("Arial", 11, "bold")
    ).pack(pady=(15, 2))

    tk.Label(
        janela,
        text="Nome do arquivo:",
        font=("Arial", 10)
    ).pack()

    tk.Label(
        janela,
        text=arquivo,
        font=("Arial", 10)
    ).pack()

    #Janela se some apois 1,5 segundos
    janela.after(1500, janela.destroy)
    janela.mainloop()
        

#Disparar notificação
def notificar(arquivo):

    #Dispara som, caso falhe, pula
    try:
        winsound.Beep(1000,300)
    except Exception:
        pass

    #Chama função de aviso
    mostrar_popup(arquivo)
    
    
