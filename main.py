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

        # Formata o título
        nome_base = janela.formatar_nome_janela(titulo)

        # Adiciona data e horário para evitar nomes repetidos
        data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        nome_arquivo = f"{nome_base}-{data_hora}"

        # Monta o caminho de destino
        pasta = os.path.dirname(caminho)
        extensao = os.path.splitext(caminho)[1]

        novo_caminho = os.path.join(
            pasta,
            f"{nome_arquivo}{extensao}"
        )

        # Evita sobrescrever um arquivo existente
        contador = 1

        while os.path.exists(novo_caminho):
            nome_alternativo = f"{nome_arquivo}-{contador}"
            novo_caminho = os.path.join(
                pasta,
                f"{nome_alternativo}{extensao}"
            )
            contador += 1

        # Renomeia o replay
        os.rename(caminho, novo_caminho)

        obs.script_log(obs.LOG_INFO, f"Título original: {titulo}")
        obs.script_log(obs.LOG_INFO, f"Nome formatado: {nome_arquivo}")
        obs.script_log(obs.LOG_INFO, f"Replay renomeado: {novo_caminho}")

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