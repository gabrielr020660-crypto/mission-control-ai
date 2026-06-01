"""Regras de decisão e geração de alertas para EnviroSat."""


def avaliar(dados):
    """Avalia a telemetria e retorna uma lista de alertas."""
    alertas = []

    if dados["sensor_termico_celsius"] >= 60:
        alertas.append({
            "nivel": "CRÍTICO",
            "codigo": "FOCO_TERMICO",
            "mensagem": "Sensor térmico detectou temperatura compatível com possível foco de incêndio.",
            "impacto_terrestre": "Pode indicar incêndio florestal ou queimada, exigindo resposta rápida de brigadas ambientais."
        })

    if dados["energia_disponivel_percentual"] < 30:
        alertas.append({
            "nivel": "CRÍTICO",
            "codigo": "ENERGIA_BAIXA",
            "mensagem": "Energia disponível abaixo do limite seguro para operação contínua.",
            "impacto_terrestre": "Pode atrasar a coleta e transmissão de imagens usadas no monitoramento ambiental."
        })

    if dados["buffer_imagens_percentual"] > 85:
        alertas.append({
            "nivel": "ALTO",
            "codigo": "BUFFER_QUASE_CHEIO",
            "mensagem": "Buffer de imagens próximo da capacidade máxima.",
            "impacto_terrestre": "Imagens importantes de desmatamento ou incêndio podem ser perdidas se o downlink não ocorrer logo."
        })

    if dados["precisao_geolocalizacao_metros"] > 25:
        alertas.append({
            "nivel": "ALTO",
            "codigo": "GEOLOCALIZACAO_RUIM",
            "mensagem": "Precisão de geolocalização fora do padrão ideal.",
            "impacto_terrestre": "Equipes em campo podem receber coordenadas menos confiáveis para agir contra desmatamento ou queimadas."
        })

    if dados["sensor_optico_qualidade_percentual"] < 70:
        alertas.append({
            "nivel": "MÉDIO",
            "codigo": "QUALIDADE_OPTICA_BAIXA",
            "mensagem": "Qualidade do sensor óptico abaixo do ideal.",
            "impacto_terrestre": "A análise visual de áreas protegidas pode ficar menos precisa."
        })

    if dados["janela_downlink_minutos"] < 5:
        alertas.append({
            "nivel": "MÉDIO",
            "codigo": "DOWNLINK_CURTO",
            "mensagem": "Janela de downlink muito curta para transmissão completa dos dados.",
            "impacto_terrestre": "Relatórios ambientais podem chegar com atraso para órgãos de fiscalização."
        })

    if not alertas:
        alertas.append({
            "nivel": "NORMAL",
            "codigo": "SEM_ANOMALIAS",
            "mensagem": "Nenhuma anomalia crítica detectada no momento.",
            "impacto_terrestre": "O monitoramento ambiental segue operando normalmente."
        })

    return alertas


def formatar(alertas):
    linhas = []
    for alerta in alertas:
        linhas.append(
            f"[{alerta['nivel']}] {alerta['codigo']}: {alerta['mensagem']}\n"
            f"Impacto terrestre: {alerta['impacto_terrestre']}"
        )
    return "\n\n".join(linhas)
