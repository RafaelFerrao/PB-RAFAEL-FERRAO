import sqlite3
import csv
import argparse

parser = argparse.ArgumentParser(description="Executa consulta SQL em um banco SQLite e exporta para CSV.")
parser.add_argument("--db", default="../db_sqlite/biblioteca.sqlite", help="Caminho para o banco de dados SQLite.")
parser.add_argument("--sql", required=True, help="Arquivo contendo a consulta SQL.")
parser.add_argument("--cols", default="", help="Arquivo contendo os nomes das colunas (opcional).")
parser.add_argument("--sep", default=";", help="Separador do arquivo CSV (padrão: ';').")
parser.add_argument("--out", default="output.csv", help="Caminho do arquivo de saída CSV.")
args = parser.parse_args()

# Conexão com o banco de dados
conn = sqlite3.connect(args.db)
cursor = conn.cursor()

# Lê a consulta SQL
with open(args.sql, "r") as sql_file:
    sql_query = sql_file.read()

# Executa a consulta
cursor.execute(sql_query)
result = cursor.fetchall()

# Preenche o cabeçalho do csv
if args.cols:  
    with open(args.cols, "r") as cols_file:
        cols_names = cols_file.read().splitlines()
else:  # se n especificado, usa os cabeçalhos da consulta
    cols_names = [desc[0] for desc in cursor.description]

# Escreve o CSV
with open(args.out, "w", newline="") as out_file:
    writer = csv.writer(out_file, delimiter=args.sep)
    writer.writerow(cols_names)
    for row in result:
        row = [str(col).replace(args.sep, " ") if isinstance(col, str) else col for col in row]
        writer.writerow(row)

print(f"Arquivo CSV gerado com sucesso em '{args.out}'.")

conn.close()
