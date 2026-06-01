# 🚀 Mission Control AI — EnviroSat

## Integrantes
- Gustavo Guedes — RM 569779;
- Lucas Angelo — RM 569530;
- Gabriel Rodrigues – RM 569322;

> Substitua o RM e a turma antes de entregar. Se o trabalho for em dupla ou trio, adicione os outros integrantes aqui.

## O que o projeto faz

O **Mission Control AI — EnviroSat** é um sistema em Python que simula o monitoramento de um satélite ambiental. Ele gera dados simulados de telemetria, identifica anomalias por meio de regras em Python e usa IA generativa pela Ollama Cloud para explicar o estado da missão em linguagem natural.

A ideia principal é mostrar como dados orbitais podem ajudar problemas reais na Terra, como detecção de queimadas, monitoramento de áreas protegidas e resposta rápida contra desmatamento.

## Trilha escolhida

**EnviroSat — Observação Ambiental**

O satélite simulado monitora:

- Sensor térmico
- Sensor óptico
- Buffer de imagens
- Precisão de geolocalização
- Energia disponível
- Janela de downlink

## Persona atendida

A persona principal é um **operador de centro de controle ambiental**, que precisa receber alertas claros sobre riscos técnicos do satélite e entender como isso afeta ações na Terra, como combate a incêndios e fiscalização ambiental.

## Tecnologias utilizadas

- Python 3.10+
- Ollama Cloud API
- Modelo `gpt-oss:120b`
- Rich
- prompt-toolkit
- PyFiglet
- python-dotenv

## Estrutura do projeto

```text
mission-control-ai/
├── README.md
├── main.py
├── banner_ascii.py
├── requirements.txt
├── .env.example
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── ui.py
│   ├── engine.py
│   ├── telemetria.py
│   └── alertas.py
├── prompts/
│   └── system_prompt.md
├── data/
│   └── cenarios.json
└── assets/
```

## Como executar

### 1. Criar ambiente virtual

```bash
python -m venv .venv
```

### 2. Ativar ambiente virtual

No Windows:

```bash
.venv\Scripts\activate
```

No Linux/Mac:

```bash
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar a chave da Ollama

Copie o arquivo `.env.example` e crie um arquivo chamado `.env`:

```bash
copy .env.example .env
```

Depois, coloque sua chave real:

```env
OLLAMA_API_KEY=sua_chave_aqui
```

> Nunca envie o arquivo `.env` para o GitHub.

### 5. Rodar o projeto

```bash
python main.py
```

## Comandos da CLI

- `/help` — mostra os comandos
- `/status` — exibe a telemetria atual
- `/about` — explica a proposta do projeto
- `/clear` — limpa a tela
- `/exit` — encerra o programa

Também é possível fazer perguntas livres, por exemplo:

```text
Como está a missão?
Existe risco de incêndio?
A energia do satélite está segura?
O que acontece se o buffer de imagens ficar cheio?
Qual é o impacto terrestre dessa falha?
```

## Regras de decisão implementadas

O sistema gera alertas quando encontra situações como:

- Temperatura térmica muito alta: possível foco de incêndio
- Energia disponível abaixo de 30%
- Buffer de imagens acima de 85%
- Precisão de geolocalização pior que 25 metros
- Qualidade óptica abaixo de 70%
- Janela de downlink menor que 5 minutos

## Exemplos de impacto terrestre

- Um sensor térmico muito alto pode indicar incêndio ou queimada.
- Energia baixa pode atrasar a transmissão de imagens ambientais.
- Buffer cheio pode causar perda de imagens importantes.
- Geolocalização ruim pode dificultar a atuação de equipes em campo.

## Prints

Coloque nesta pasta depois de rodar o projeto:

- `assets/screenshot_banner.png`
- `assets/screenshot_analise.png`

## Link do vídeo

Coloque aqui o link do YouTube depois de gravar:

```text
https://www.youtube.com/watch?v=SEU_VIDEO_AQUI
```

## Link do GitHub

Coloque aqui o link do repositório público:

```text
https://github.com/SEU_USUARIO/mission-control-ai
```
