import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import prettytable
from utils.logger_config import setup_logger

INPUT_DIR = '../volume/processed'
OUTPUT_DIR = '../volume/output'

LOGGER = setup_logger('job', '../logs/job.log')

def format_currency_to_nominal(value) -> str:
    """Converte valores para formato compacto (K, M, B)."""
    if value >= 1e9:
        return f"${value / 1e9:.1f}B"
    elif value >= 1e6:
        return f"${value / 1e6:.1f}M"
    elif value >= 1e3:
        return f"${value / 1e3:.1f}K"
    else:
        return f"${value:.1f}"

def save_txt_report(filename, answers) -> None:
    """Salva respostas em um arquivo de texto."""
    with open(filename, "w") as f:
        for ans in answers:
            f.write(ans + "\n")

def set_sns_theme() -> None:
    """Define as configurações de estilização dos gráficos."""
    sns.set_theme(
        style="whitegrid",
        rc={
            "axes.edgecolor": ".4",
            "axes.labelsize": 12,
            "axes.titlesize": 14,
            "axes.titleweight": "bold",
            "legend.frameon": False,
            "figure.dpi": 300,
            "font.family": "serif",
            "axes.spines.right": False, 
            "axes.spines.top": False,
        }
    )


# Questões
def q1(df) -> str:
    """Qual é a artista que mais aparece nessa lista e possui a maior média de faturamento bruto (Actual gross)?"""
    result = df.groupby("Artist")["Actual gross"].mean().sort_values(ascending=False).head(1)
    # É mais seguro usar a média de faturamento bruto, pois teve empate nas aparicoes de cantoras (taylor e madonna).
    return result.index[0]

def q2(df) -> str:
    """Das turnês que aconteceram dentro de um ano, qual a turnê com a maior média de faturamento bruto (Average gross)"""
    same_year = df[df["Start year"] == df["End year"]]
    result = same_year.groupby("Tour title")["Actual gross"].mean().sort_values(ascending=False).head(1)
    return result.index[0]

def q3(df) -> str:
    """Top 3 turnês com shows mais lucrativos (Average Adjusted gross per show)"""
    df = df.copy()
    df["Average gross per show"] = df["Adjusted gross (in 2022 dollars)"] / df["Shows"]
    result = (
        df.groupby(["Tour title", "Artist"])["Average gross per show"]
        .mean()
        .sort_values(ascending=False)
        .head(3)
        .reset_index()
    )
    table = prettytable.PrettyTable() # Usei o pretty table pra formatar a saída (adoro essa bib)
    table.field_names = ["Rank", "Valor por Show", "Artista", "Turnê"]
    for i, row in result.iterrows():
        table.add_row([i + 1, format_currency_to_nominal(row["Average gross per show"]), row["Artist"], row["Tour title"]])
    return table


def q4(df, artist, output_path="") -> None:
    """Para a artista que mais aparece nessa lista e que tenha o maior somatório de faturamento bruto, criar gráfico de linhas
    que mostra o faturamento por ano da turne (use a coluna Start year)"""
    data = df[df["Artist"] == artist].copy()
    data = data[["Tour title", "Start year", "End year", "Actual gross"]].sort_values(by="Start year")

    faturamento_por_ano = data.groupby("Start year")["Actual gross"].sum().reset_index()
    faturamento_map = faturamento_por_ano.set_index("Start year")["Actual gross"]
    data["Total Gross for Year"] = data["Start year"].map(faturamento_map)

    plt.figure(figsize=(14, 7))
    set_sns_theme()

    sns.lineplot(data=faturamento_por_ano, x="Start year", y="Actual gross",
                 marker="o", linewidth=2.5, color="royalblue", label="Faturamento no ano")
    sns.scatterplot(data=data, x="Start year", y="Total Gross for Year",
                    hue="Tour title", s=200, palette="colorblind", zorder=5)

    plt.title(f"Evolução do Faturamento das Turnês de {artist}", fontsize=16, weight="bold")
    plt.xlabel("Ano", labelpad=10)
    plt.ylabel("Faturamento Bruto (USD)")
    # plt.xticks(rotation=45, ha="right")
    plt.xticks(range(2012, 2024, 1))

    plt.gca().get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x / 1e6:.1f}M"))
    plt.legend(title="Turnês", bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout(rect=[0, 0, 0.85, 1])
    plt.savefig(output_path + "/Q4.png", dpi=300, bbox_inches="tight")


def q5(df, output_path="") -> None:
    """Top 5 artistas com mais shows (gráfico de barras)."""
    top5 = df.groupby("Artist")["Shows"].sum().sort_values(ascending=False).head(5).reset_index()

    plt.figure(figsize=(10, 6))
    set_sns_theme()
    
    ax = sns.barplot(data=top5, x="Artist", y="Shows", legend=False)

    for bar in ax.containers:
        ax.bar_label(bar, fontsize=10)

    plt.title("Top 5 Artistas com Mais Shows", fontsize=16)
    plt.xlabel("Artista", labelpad=10)
    plt.ylabel("Número de Shows")
    plt.tight_layout()
    plt.savefig(output_path + "/Q5.png", dpi=300, bbox_inches="tight")


if __name__ == "__main__":

    file_path = f"{INPUT_DIR}/csv_limpo.csv"

    LOGGER.info(">>> Iniciando processo de análise.")

    LOGGER.info(f"Lendo o arquivo CSV de '{file_path}'")
    df = pd.read_csv(file_path)
    LOGGER.info(f"Arquivo lido com sucesso. {len(df)} linhas carregadas. ({df.memory_usage(deep=True).sum()} bytes)")

    try:
        ans_q1 = q1(df)
        ans_q2 = q2(df)
        ans_q3 = q3(df)

        # salvar relatório
        LOGGER.info(f"Salvando relatório de respostas em '{OUTPUT_DIR}/respostas.txt'")
        save_txt_report(OUTPUT_DIR + "/respostas.txt", [
            f"Q1 - Artista com maior média de faturamento bruto: {ans_q1}",
            f"Q2 - Turnê de um ano com maior média de faturamento bruto: {ans_q2}",
            "Q3 - Top 3 turnês com shows mais lucrativo:",
            str(ans_q3)
        ])
        LOGGER.info("Relatório salvo com sucesso!")

        # salvar gráficos
        LOGGER.info(f"Salvando gráficos em '{OUTPUT_DIR}/Q4.png' e '{OUTPUT_DIR}/Q5.png'")
        q4(df, ans_q1, output_path=OUTPUT_DIR)
        q5(df, output_path=OUTPUT_DIR)
        LOGGER.info(">>> Processo de análise concluído com sucesso.")

    except Exception as e:
        LOGGER.info(f"Erro ao gerar relatório: {e}")
