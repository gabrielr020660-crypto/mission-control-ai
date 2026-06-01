"""Motor de análise da Mission Control AI."""
import os
from pathlib import Path
from dotenv import load_dotenv
from ollama import Client

from src import telemetria
from src import alertas

TRILHA = "EnviroSat — Observação Ambiental"
MODELO = "gpt-oss:120b"

load_dotenv()


def load_system_prompt():
    caminho = Path("prompts/system_prompt.md")
    if caminho.exists():
        return caminho.read_text(encoding="utf-8")
    return "Você é um assistente de missão espacial ambiental."


def llm(prompt, system=None, max_tokens=800, temperature=0.3):
    """Envia prompt ao gpt-oss:120b via Ollama Cloud e retorna texto."""
    api_key = os.environ.get("OLLAMA_API_KEY")

    if not api_key or api_key == "sua_chave_aqui_sem_aspas":
        return resposta_local(prompt)

    try:
        client = Client(
            host="https://ollama.com",
            headers={"Authorization": "Bearer " + api_key}
        )
        mensagens = []
        if system:
            mensagens.append({"role": "system", "content": system})
        mensagens.append({"role": "user", "content": prompt})

        return client.chat(
            model=MODELO,
            messages=mensagens,
            options={"num_predict": max_tokens, "temperature": temperature},
            stream=False
        )["message"]["content"].strip()
    except Exception as e:
        return (
            "⚠️ Erro ao consultar a IA via Ollama Cloud.\n"
            f"Detalhe técnico: {e}\n\n"
            "Para o vídeo, confira se o arquivo .env existe e se OLLAMA_API_KEY está correta.\n"
            "Enquanto isso, segue análise local:\n\n"
            + resposta_local(prompt)
        )


def resposta_local(prompt):
    """Fallback simples caso a chave da Ollama não esteja configurada."""
    return (
        "Análise operacional EnviroSat:\n\n"
        "A telemetria foi processada pelo sistema e os alertas foram avaliados por regras em Python. "
        "Quando houver sensor térmico alto, energia baixa, buffer cheio ou geolocalização ruim, a missão deve priorizar "
        "a preservação dos dados ambientais e a transmissão para equipes terrestres.\n\n"
        "Impacto na Terra: falhas nesse satélite podem atrasar a identificação de queimadas, desmatamento ou riscos em áreas protegidas. "
        "Por isso, a recomendação é priorizar downlink dos dados críticos, economizar energia e avisar o centro de controle ambiental.\n\n"
        "Observação: esta é uma resposta local porque a API Key da Ollama não foi configurada ou houve erro na chamada."
    )


class MissionEngine:
    """Motor de análise da missão EnviroSat."""

    def __init__(self):
        self.trilha = TRILHA
        self.system_prompt = load_system_prompt()
        self.ultima_telemetria = None
        self.ultimos_alertas = []

    def is_ready(self):
        return True

    def about(self):
        return (
            "Este projeto simula o EnviroSat-01, um satélite de observação ambiental.\n\n"
            "A missão monitora regiões como Amazônia, Pantanal e Cerrado usando sensores térmicos e ópticos. "
            "O sistema gera telemetria simulada, avalia alertas por regras em Python e usa IA generativa para explicar "
            "o estado da missão em linguagem natural.\n\n"
            "Persona atendida: operador de centro de controle ambiental, que precisa entender rapidamente riscos de incêndio, "
            "desmatamento, perda de imagens e atrasos de transmissão."
        )

    def status_snapshot(self):
        dados = telemetria.coletar()
        lista_alertas = alertas.avaliar(dados)
        self.ultima_telemetria = dados
        self.ultimos_alertas = lista_alertas

        return (
            "STATUS ATUAL DA MISSÃO\n\n"
            + telemetria.formatar(dados)
            + "\n\nALERTAS\n\n"
            + alertas.formatar(lista_alertas)
        )

    def analyze(self, pergunta_usuario):
        """Analisa a pergunta com base na telemetria + alertas + IA."""
        cenario = self._detectar_cenario(pergunta_usuario)
        dados = telemetria.coletar(cenario=cenario)
        lista_alertas = alertas.avaliar(dados)
        self.ultima_telemetria = dados
        self.ultimos_alertas = lista_alertas

        prompt = f"""
Você está analisando a missão EnviroSat-01.

PERGUNTA DO OPERADOR:
{pergunta_usuario}

TELEMETRIA ATUAL:
{telemetria.formatar(dados)}

ALERTAS GERADOS POR REGRAS PYTHON:
{alertas.formatar(lista_alertas)}

Responda em português do Brasil, com linguagem clara para um operador de centro de controle ambiental.
Estruture a resposta em:
1. Diagnóstico da missão
2. Risco técnico
3. Impacto terrestre
4. Ação recomendada
Não invente dados fora da telemetria informada.
""".strip()

        return llm(prompt, system=self.system_prompt)

    def _detectar_cenario(self, texto):
        texto = texto.lower()
        if "incêndio" in texto or "incendio" in texto or "fogo" in texto or "queimada" in texto:
            return "incendio"
        if "energia" in texto or "bateria" in texto:
            return "energia_baixa"
        if "buffer" in texto or "imagem" in texto or "imagens" in texto:
            return "buffer_cheio"
        if "localização" in texto or "localizacao" in texto or "geolocalização" in texto or "coordenada" in texto:
            return "geolocalizacao_ruim"
        if "normal" in texto or "estável" in texto or "estavel" in texto:
            return "normal"
        return "aleatorio"
