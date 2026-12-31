"""
Monitor de Processo - v0.1
Detecta anomalias na temperatura de um biorreator (processo farmacêutico).

Etapas:
1. Gera dados simulados (ou lê um CSV real, se existir)
2. Calcula média, desvio padrão e limites de controle (média ± 3σ)
3. Marca os pontos fora dos limites como anomalias
4. Gera um gráfico e um relatório no terminal
"""

import csv
import random
import statistics
import sys
from datetime import datetime, timedelta

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

ARQUIVO_DADOS = "dados_biorreator.csv"
SETPOINT = 37.0       # °C - temperatura ideal do processo
N_LEITURAS = 288      # 24h com uma leitura a cada 5 min


def gerar_dados_simulados(caminho, n=N_LEITURAS):
    """Cria um CSV com leituras de temperatura e algumas anomalias propositais."""
    random.seed(7)
    inicio = datetime(2026, 12, 1, 0, 0)
    anomalias = {60: 39.2, 61: 39.5, 150: 34.6, 230: 39.8}  # índice: valor

    with open(caminho, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["timestamp", "temperatura"])
        for i in range(n):
            horario = inicio + timedelta(minutes=5 * i)
            temp = anomalias.get(i, random.gauss(SETPOINT, 0.25))
            escritor.writerow([horario.strftime("%Y-%m-%d %H:%M"), round(temp, 2)])


def ler_dados(caminho):
    """Lê o CSV e devolve duas listas: horários e temperaturas."""
    horarios, temperaturas = [], []
    try:
        with open(caminho, encoding="utf-8") as f:
            for linha in csv.DictReader(f):
                try:
                    horario = datetime.strptime(linha["timestamp"], "%Y-%m-%d %H:%M")
                    temperatura = float(linha["temperatura"])
                except (KeyError, TypeError, ValueError):
                    print(f"Linha ignorada (dado inválido): {linha}")
                    continue
                horarios.append(horario)
                temperaturas.append(temperatura)
    except FileNotFoundError:
        print(f"Arquivo '{caminho}' não encontrado. Gerando dados simulados...")
        gerar_dados_simulados(caminho)
        return ler_dados(caminho)
    return horarios, temperaturas


def calcular_limites(valores):
    """Limites de controle estatístico: média ± 3 desvios padrão.
    Usa a mediana e o desvio sem extremos para que as próprias anomalias
    não 'abram' os limites."""
    centro = statistics.median(valores)
    normais = [v for v in valores if abs(v - centro) < 1.5]
    media = statistics.mean(normais)
    desvio = statistics.stdev(normais)
    return media, media - 3 * desvio, media + 3 * desvio


def detectar_anomalias(horarios, valores, lic, lsc):
    """Devolve uma lista de (horário, valor) fora dos limites."""
    return [(h, v) for h, v in zip(horarios, valores) if v < lic or v > lsc]


def plotar(horarios, valores, media, lic, lsc, anomalias):
    plt.figure(figsize=(12, 5))
    plt.plot(horarios, valores, color="#1f6feb", linewidth=1, label="Temperatura")
    plt.axhline(media, color="gray", linestyle="--", linewidth=1, label=f"Média ({media:.2f} °C)")
    plt.axhline(lsc, color="#d1242f", linestyle=":", label=f"Limite superior ({lsc:.2f} °C)")
    plt.axhline(lic, color="#d1242f", linestyle=":", label=f"Limite inferior ({lic:.2f} °C)")
    if anomalias:
        ah, av = zip(*anomalias)
        plt.scatter(ah, av, color="#d1242f", s=60, zorder=5, label="Anomalia")
    plt.title("Monitor de Processo – Temperatura do Biorreator (24h)")
    plt.xlabel("Horário")
    plt.ylabel("Temperatura (°C)")
    plt.legend(loc="lower right", fontsize=8)
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("grafico_monitor.png", dpi=150)
    print("Gráfico salvo em grafico_monitor.png")


def main() -> int:
    horarios, temperaturas = ler_dados(ARQUIVO_DADOS)
    try:
        media, lic, lsc = calcular_limites(temperaturas)
    except statistics.StatisticsError:
        print(
            "O cálculo precisa de pelo menos duas leituras válidas após excluir os pontos extremos. "
            f"O total de leituras válidas no CSV foi {len(temperaturas)}.",
            file=sys.stderr,
        )
        return 1

    anomalias = detectar_anomalias(horarios, temperaturas, lic, lsc)

    print(f"\nLeituras analisadas: {len(temperaturas)}")
    print(f"Média: {media:.2f} °C | Limites: {lic:.2f} a {lsc:.2f} °C")
    print(f"Anomalias encontradas: {len(anomalias)}")
    for h, v in anomalias:
        print(f"  ⚠ {h:%H:%M} -> {v:.2f} °C")

    plotar(horarios, temperaturas, media, lic, lsc, anomalias)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
