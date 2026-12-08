import obspython as obs
import os
import threading
import importlib
from datetime import datetime

import janela
import notificacao

# Atualiza os módulos quando o script é carregado
importlib.reload(janela)
importlib.reload(notificacao)

# Executa a notificação fora do evento principal do OBS
def executar_notificacao(nome_arquivo):
    try:
        notificacao.notificar(nome_arquivo)
    except Exception as erro:
        obs.script_log(
            obs.LOG_ERROR,
            f"Erro ao exibir notificação: {erro}"
        )

# Salva e renomeia o replay
def salvar_replay():
    try:
        # Obtém o caminho do último replay
        caminho = obs.obs_frontend_get_last_replay()

        if not caminho or not os.path.isfile(caminho):
            obs.script_log(obs.LOG_WARNING, "Replay não encontrado.")
            return

        # Coleta o título original
        titulo = janela.coleta_nome_janela_ativa()

        nome_arquivo = janela.formatar_nome_janela(titulo)

        # Monta o caminho de destino
        pasta = os.path.dirname(caminho)
        extensao = os.path.splitext(caminho)[1]

        novo_caminho = os.path.join(
            pasta,
            f"{nome_arquivo}{extensao}"
        )

        # Renomeia o replay
        os.rename(caminho, novo_caminho)

        # Inicia a notificação em outra thread
        threading.Thread(
            target=executar_notificacao,
            args=(nome_arquivo,),
            daemon=True
        ).start()

    except Exception as erro:
        obs.script_log(
            obs.LOG_ERROR,
            f"Erro ao salvar replay: {erro}"
        )

# Evento do OBS
def on_event(event):
    if event == obs.OBS_FRONTEND_EVENT_REPLAY_BUFFER_SAVED:
        salvar_replay()


# Carrega o script
def script_load(settings):
    obs.obs_frontend_add_event_callback(on_event)

    obs.script_log(
        obs.LOG_INFO,
        "Script de replay carregado!"
    )


# Descrição
def script_description():
    return "Renomeia replays, reproduz som e exibe notificação."