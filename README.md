# OBS Replay Renamer

Um pequeno script em Python para automatizar o salvamento de replays no **OBS Studio**. Quando um replay é salvo, o script tenta identificar o título da janela que está em primeiro plano, usa esse título para gerar um nome de arquivo e, em seguida, renomeia o vídeo. Ao final, reproduz um aviso sonoro e mostra uma pequena janela de confirmação.

> **Tipo de projeto:** este é um projeto de teste e aprendizado, desenvolvido para praticar Python, divisão de responsabilidades entre módulos, manipulação de arquivos, integração com o OBS Studio e criação de notificações simples no Windows. Não é um plugin oficial do OBS nem uma ferramenta pronta para uso em produção.

## Funcionalidades

- Detecta o evento de replay salvo pelo OBS.
- Consulta o caminho do último replay salvo.
- Captura o título da janela que está em primeiro plano no Windows.
- Limpa caracteres que não podem ser usados em nomes de arquivos no Windows.
- Gera um nome com o título da janela e a data e hora do salvamento.
- Renomeia o vídeo mantendo a extensão original, por exemplo `.mp4`.
- Reproduz um aviso sonoro.
- Exibe um popup temporário confirmando o salvamento.

Exemplo de nome gerado:

```text
cyberpunk-2077-2026-12-08_17-45-32.mp4
```

O nome exato depende do título da janela capturado pelo Windows e do formato de data e hora definido em `janela.py`.

## Estrutura do projeto

Mantenha os três arquivos na mesma pasta:

```text
aviso/
├── main.py
├── janela.py
└── notificacao.py
```

O OBS deve carregar **somente o `main.py`**. Os outros dois arquivos são módulos auxiliares importados por ele.

### `main.py`

É o arquivo principal e faz a integração com o OBS. Ele:

1. Registra um callback para o evento `OBS_FRONTEND_EVENT_REPLAY_BUFFER_SAVED`.
2. Obtém o caminho do último replay salvo.
3. Chama as funções de `janela.py` para coletar e formatar o título.
4. Monta o novo caminho e renomeia o vídeo.
5. Chama `notificacao.py` para emitir o aviso sonoro e exibir o popup.
6. Registra mensagens de sucesso ou erro no log do OBS.

### `janela.py`

Cuida da identificação e da formatação do nome:

- `coleta_nome_janela_ativa()` captura e retorna o título original da janela em primeiro plano.
- `formatar_nome_janela(texto)` remove caracteres inválidos para nomes de arquivos, substitui espaços e acrescenta a data e a hora.

A formatação de data e hora fica centralizada em `formatar_nome_janela()`. Assim, o `main.py` recebe o nome pronto para usar na renomeação.

### `notificacao.py`

Cuida da notificação ao usuário:

- `notificar(arquivo)` tenta reproduzir um beep com `winsound`.
- `mostrar_popup(arquivo)` cria uma janela simples com o nome do replay e fecha automaticamente após alguns segundos.

## Requisitos

- Windows, pois o projeto utiliza `ctypes.windll.user32` para consultar a janela ativa e `winsound` para reproduzir o beep.
- OBS Studio com suporte a scripts Python.
- Python 3 de 64 bits para uma instalação do OBS de 64 bits (ou arquiteturas correspondentes).
- Tkinter disponível na instalação do Python utilizada pelo OBS.

O projeto utiliza módulos da biblioteca padrão do Python: `ctypes`, `datetime`, `os`, `threading`, `importlib`, `tkinter` e `winsound`. **Não é necessário instalar essas bibliotecas com `pip`.** O módulo `obspython` é fornecido pelo ambiente de scripts do próprio OBS; ele não deve ser instalado com `pip`.

A documentação do OBS orienta que, no Windows, a instalação do Python deve corresponder à arquitetura do OBS e que o caminho do Python deve ser informado na aba **Python Settings** da janela de Scripts. Consulte a [documentação oficial de scripting do OBS](https://docs.obsproject.com/scripting).

## Como configurar e executar

### 1. Instale ou localize uma versão compatível do Python

Use uma instalação do Python cuja arquitetura corresponda à do OBS. Em uma instalação padrão de OBS 64 bits, utilize Python 64 bits.

Para descobrir o caminho do executável do Python 3.12, por exemplo, abra o Prompt de Comando e execute:

```bat
py -3.12 -c "import sys; print(sys.executable)"
```

O comando imprime o caminho completo do `python.exe`. No OBS, normalmente será necessário informar a **pasta de instalação do Python**, e não o caminho do executável. Exemplo ilustrativo:

```text
C:\Users\SeuUsuario\AppData\Local\Programs\Python\Python312
```

Use o caminho real exibido no seu computador. A versão selecionada também precisa ser compatível com a versão do OBS instalada.

### 2. Confira se o Tkinter está disponível

No Prompt de Comando, execute:

```bat
py -3.12 -m tkinter
```

Se o Tkinter estiver instalado corretamente, uma pequena janela de teste será aberta. Feche essa janela depois da verificação.

### 3. Informe o Python ao OBS

1. Abra o OBS Studio.
2. Acesse **Ferramentas (Tools) → Scripts**.
3. Abra a aba **Python Settings**.
4. No campo **Python Install Path**, informe a pasta da instalação do Python compatível com a arquitetura do OBS.
5. Confira se o OBS reconheceu/carregou o Python. Caso não reconheça, verifique a versão, a arquitetura e o caminho informado.

### 4. Adicione o script principal

1. Na janela **Scripts**, volte para a aba de scripts.
2. Clique no botão **+**.
3. Selecione o arquivo `main.py` dentro da pasta do projeto.
4. Confira se aparece a mensagem `Script de replay carregado!` no log do OBS.

Não adicione `janela.py` nem `notificacao.py` separadamente. Eles precisam permanecer na mesma pasta de `main.py` para que os imports funcionem.

### 5. Configure e inicie o Replay Buffer

1. Nas configurações do OBS, abra a seção **Saída (Output)** e localize as opções do **Replay Buffer**.
2. Ative o Replay Buffer e configure a duração desejada do replay e a pasta de gravação, conforme sua preferência.
3. Aplique as configurações.
4. Inicie o Replay Buffer pelo controle correspondente do OBS.
5. Em **Configurações → Teclas de atalho (Hotkeys)**, confira ou configure a tecla para **Save Replay**. Neste projeto, o exemplo de uso é pressionar `F9`, desde que essa tecla esteja configurada no OBS.

Com o Replay Buffer iniciado, pressione a tecla de salvar replay. Quando o OBS emitir o evento de replay salvo, o script tentará renomear o arquivo e mostrar a notificação.

## Como conferir se funcionou

Abra o log do OBS e procure mensagens semelhantes a estas:

```text
Script de replay carregado!
Título original: Cyberpunk 2077
Nome formatado: cyberpunk-2077-2026-12-08_17-45-32
Replay renomeado: C:/Users/SeuUsuario/Videos/...
```

O arquivo renomeado deve permanecer na mesma pasta em que o OBS salvou o replay originalmente. A extensão do vídeo é preservada.

## Observações e limitações conhecidas

- **A janela capturada pode ser a do OBS, e não a do jogo.** A função `GetForegroundWindow()` retorna a janela que está em primeiro plano no momento em que é chamada. Como o script consulta essa informação quando processa o evento do OBS, o título capturado pode ser o do próprio OBS. Isso depende do foco da janela e do momento em que o evento é processado.
- **A notificação é uma janela Tkinter simples.** O comportamento do popup pode variar conforme o ambiente Python/Windows. O script inicia a notificação separadamente para evitar bloquear o processamento do evento principal do OBS.
- **O script depende do caminho do último replay informado pelo OBS.** Se o arquivo não existir ou ainda não estiver acessível, a renomeação não será realizada e uma mensagem de aviso/erro aparecerá no log.
- **Evite editar os arquivos enquanto o OBS estiver usando uma versão antiga deles.** Depois de alterar o código, recarregue o script na janela Scripts do OBS. Se necessário, remova e adicione novamente o `main.py` ou reinicie o OBS.
- Este projeto foi desenvolvido para aprendizado e uso pessoal. Faça testes com replays curtos antes de depender dele para gravações importantes.

## Tecnologias e conceitos praticados

- Python e divisão do programa em módulos.
- Funções e importação de módulos.
- Manipulação de strings e formatação de data/hora.
- `ctypes` e chamadas à API do Windows.
- Manipulação e renomeação de arquivos com `os`.
- Tratamento de exceções com `try/except`.
- Eventos e callbacks do OBS com `obspython`.
- Notificações com Tkinter e sons com `winsound`.
- Execução de tarefas em uma thread separada.

## Referências

- [Documentação oficial do OBS Studio — Python/Lua Scripting](https://docs.obsproject.com/scripting)
- [Guia de scripting do OBS](https://obsproject.com/kb/scripting-guide)
