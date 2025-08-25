import pandas as pd
import re
from pathlib import Path
from utils.logger_config import setup_logger


LOGGER = setup_logger('etl', '../logs/etl.log')
INPUT_DIR = Path('../volume/raw')
OUTPUT_DIR = Path('../volume/processed')
OUTPUT_FILENAME = 'csv_limpo.csv'


def clear_string(s: str) -> str:
    """Remove todos caracteres entre '[' e ']', e mantem apenas a-z, A-Z, 0-9, e espacos."""
    RE_BRACKETS = re.compile(r'\[.*?\]')
    RE_ALFANUMERIC = re.compile(r'[^a-zA-Z0-9\s]')

    s = RE_BRACKETS.sub('', s)
    s = RE_ALFANUMERIC.sub('', s)
    return s.strip()


def load_data(file_path: Path) -> pd.DataFrame:
    """Carrega o arquivo CSV em um DataFrame."""
    LOGGER.info(f"Lendo o arquivo CSV de '{file_path}'")
    df = pd.read_csv(file_path)
    LOGGER.info(f"Arquivo lido com sucesso. {len(df)} linhas carregadas. ({df.memory_usage(deep=True).sum()} bytes)")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Executa a limpeza e transformação do DataFrame."""
    COLS_TO_DROP = ['Peak', 'All Time Peak', 'Ref.']
    COLS_TO_RENAME = {'Adjustedgross (in 2022 dollars)': 'Adjusted gross (in 2022 dollars)'}
    NUMERIC_COLS = ['Actual gross', 'Adjusted gross (in 2022 dollars)', 'Average gross']

    # Drop e rename
    df = df.drop(columns=COLS_TO_DROP, errors="ignore").rename(columns=COLS_TO_RENAME)

    # Extrair anos
    years = df['Year(s)'].str.findall(r'\d{4}')
    df['Start year'] = years.str[0].astype(int)
    df['End year'] = years.str[-1].astype(int)
    df.drop(columns=['Year(s)'], inplace=True)

    # Limpeza de strings
    cols_to_clear = NUMERIC_COLS + ['Tour title']
    for col in cols_to_clear:
        df[col] = df[col].apply(clear_string)

    # Conversão numérica
    df[NUMERIC_COLS] = df[NUMERIC_COLS].astype(float)

    LOGGER.info("Dados limpos e transformados com sucesso.")
    return df


def save_data(df: pd.DataFrame, output_dir: Path) -> None:
    """Salva o DataFrame em CSV"""
    df.to_csv(OUTPUT_DIR / OUTPUT_FILENAME, index=False)
    LOGGER.info(f"Dados salvos em '{OUTPUT_DIR / OUTPUT_FILENAME}'")


def get_csv(data_dir: Path) -> Path:
    """Retorna o caminho do primeiro arquivo CSV em data_dir."""
    LOGGER.info(f"Procurando arquivo CSV em '{data_dir}'")

    csv_files = sorted(data_dir.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"Nenhum arquivo CSV encontrado em '{data_dir}'")
    return csv_files[0]


def main():

    try:
        LOGGER.info(">>> Iniciando processo de ETL.")

        input_path = get_csv(INPUT_DIR)

        # ETL
        df = load_data(input_path)
        df = clean_data(df)
        save_data(df, OUTPUT_DIR)

        LOGGER.info(">>> Processo de ETL finalizado com sucesso!")

    except Exception as e:
        LOGGER.exception(f"Erro durante o processo de ETL: {e}")


if __name__ == '__main__':
    main()