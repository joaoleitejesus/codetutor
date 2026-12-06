"""Análise do piloto do CodeTutor.

Lê data/pesquisa/resultados_pesquisa.csv (códigos anônimos P01 a P12) e gera:
- tabela por grupo (média pré e pós, ganho, quantos subiram, ficaram iguais e caíram);
- tabela do ganho médio por assunto;
- gráfico do ganho de cada participante em analise/ganho_por_participante.png.

Como rodar (na raiz do projeto):
    pip install pandas matplotlib
    python analise/analise.py

Com 12 participantes não há teste estatístico: os números são descritivos.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # gera o arquivo sem abrir janela
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
CSV = RAIZ / "data" / "pesquisa" / "resultados_pesquisa.csv"
SAIDA = Path(__file__).resolve().parent / "ganho_por_participante.png"

# Máximo de pontos de cada assunto na prova de 16 questões.
ASSUNTOS = {"variaveis": 2, "condicionais": 4, "repeticao": 6, "listas": 4}
TOTAL = sum(ASSUNTOS.values())


def carregar():
    """Lê o CSV e calcula pré, pós e ganho totais de cada participante."""
    df = pd.read_csv(CSV)
    df["pre"] = sum(df[f"pre_{a}"] for a in ASSUNTOS)
    df["pos"] = sum(df[f"pos_{a}"] for a in ASSUNTOS)
    df["ganho"] = df["pos"] - df["pre"]
    return df


def tabela_por_grupo(df):
    """Resume cada grupo: n, médias, ganho médio e mediana, e quem subiu, igualou ou caiu."""
    linhas = []
    for grupo, parte in df.groupby("grupo"):
        linhas.append(
            {
                "grupo": grupo,
                "n": len(parte),
                "media_pre": round(parte["pre"].mean(), 1),
                "media_pos": round(parte["pos"].mean(), 1),
                "ganho_medio": round(parte["ganho"].mean(), 2),
                "ganho_pp": round(parte["ganho"].mean() / TOTAL * 100, 1),
                "mediana_ganho": parte["ganho"].median(),
                "subiram": int((parte["ganho"] > 0).sum()),
                "iguais": int((parte["ganho"] == 0).sum()),
                "cairam": int((parte["ganho"] < 0).sum()),
            }
        )
    return pd.DataFrame(linhas)


def tabela_por_assunto(df):
    """Ganho médio em pontos e em % do máximo de cada assunto, por grupo."""
    linhas = []
    for assunto, maximo in ASSUNTOS.items():
        linha = {"assunto": assunto, "maximo": maximo}
        for grupo, parte in df.groupby("grupo"):
            ganho = (parte[f"pos_{assunto}"] - parte[f"pre_{assunto}"]).mean()
            linha[f"{grupo}_pontos"] = round(ganho, 2)
            linha[f"{grupo}_pct"] = round(ganho / maximo * 100, 1)
        linhas.append(linha)
    return pd.DataFrame(linhas)


def grafico(df):
    """Barras do ganho de cada participante, com cor por grupo."""
    cores = {"com_app": "#7C5CFA", "sem_app": "#A9ADC1"}
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(df["codigo"], df["ganho"], color=[cores[g] for g in df["grupo"]])
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_ylabel("Ganho (pontos, de 16)")
    ax.set_title("Ganho individual do pré para o pós-teste")
    ax.legend(
        handles=[
            plt.Rectangle((0, 0), 1, 1, color=cores["com_app"], label="Com app"),
            plt.Rectangle((0, 0), 1, 1, color=cores["sem_app"], label="Sem app"),
        ]
    )
    fig.tight_layout()
    fig.savefig(SAIDA, dpi=150)


if __name__ == "__main__":
    dados = carregar()
    print("Por grupo:")
    print(tabela_por_grupo(dados).to_string(index=False))
    print("\nPor assunto:")
    print(tabela_por_assunto(dados).to_string(index=False))
    grafico(dados)
    print(f"\nGráfico salvo em {SAIDA}")
