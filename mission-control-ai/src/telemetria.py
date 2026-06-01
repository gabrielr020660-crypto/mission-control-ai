"""Geração de telemetria simulada para a trilha EnviroSat."""
from datetime import datetime
import random


def coletar(cenario=None):
    """
    Simula uma leitura de telemetria de um satélite ambiental.

    Cenários disponíveis:
    - normal
    - incendio
    - energia_baixa
    - buffer_cheio
    - geolocalizacao_ruim
    - aleatorio ou None
    """
    if cenario is None or cenario == "aleatorio":
        cenario = random.choice(["normal", "incendio", "energia_baixa", "buffer_cheio", "geolocalizacao_ruim"])

    base = {
        "missao": "EnviroSat-01",
        "trilha": "EnviroSat — Observação Ambiental",
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "regiao_monitorada": random.choice([
            "Amazônia Legal", "Pantanal", "Cerrado", "Mata Atlântica", "Área de proteção ambiental"
        ]),
        "sensor_termico_celsius": round(random.uniform(32, 45), 1),
        "sensor_optico_qualidade_percentual": random.randint(82, 98),
        "buffer_imagens_percentual": random.randint(20, 60),
        "precisao_geolocalizacao_metros": round(random.uniform(3.0, 12.0), 1),
        "energia_disponivel_percentual": random.randint(55, 92),
        "janela_downlink_minutos": random.randint(8, 25),
        "status_orbital": "estável"
    }

    if cenario == "incendio":
        base.update({
            "sensor_termico_celsius": round(random.uniform(62, 88), 1),
            "sensor_optico_qualidade_percentual": random.randint(70, 89),
            "buffer_imagens_percentual": random.randint(55, 85),
            "status_orbital": "atenção"
        })
    elif cenario == "energia_baixa":
        base.update({
            "energia_disponivel_percentual": random.randint(12, 29),
            "janela_downlink_minutos": random.randint(3, 9),
            "status_orbital": "crítico"
        })
    elif cenario == "buffer_cheio":
        base.update({
            "buffer_imagens_percentual": random.randint(88, 99),
            "janela_downlink_minutos": random.randint(2, 7),
            "status_orbital": "atenção"
        })
    elif cenario == "geolocalizacao_ruim":
        base.update({
            "precisao_geolocalizacao_metros": round(random.uniform(28, 65), 1),
            "sensor_optico_qualidade_percentual": random.randint(60, 78),
            "status_orbital": "atenção"
        })

    return base


def formatar(dados):
    """Formata a telemetria para leitura humana."""
    return (
        f"Missão: {dados['missao']}\n"
        f"Trilha: {dados['trilha']}\n"
        f"Horário: {dados['timestamp']}\n"
        f"Região monitorada: {dados['regiao_monitorada']}\n"
        f"Status orbital: {dados['status_orbital']}\n\n"
        f"Sensor térmico: {dados['sensor_termico_celsius']} °C\n"
        f"Qualidade do sensor óptico: {dados['sensor_optico_qualidade_percentual']}%\n"
        f"Buffer de imagens: {dados['buffer_imagens_percentual']}%\n"
        f"Precisão de geolocalização: {dados['precisao_geolocalizacao_metros']} m\n"
        f"Energia disponível: {dados['energia_disponivel_percentual']}%\n"
        f"Janela de downlink: {dados['janela_downlink_minutos']} min"
    )
