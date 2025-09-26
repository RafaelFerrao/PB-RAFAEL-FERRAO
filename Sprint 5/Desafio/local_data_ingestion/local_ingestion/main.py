import polars as pl
import logging
import io
from dotenv import load_dotenv
import os
import boto3
from datetime import datetime

# Configurando logger
logging.basicConfig(filename='logs/local_ingestion.log', 
                    filemode='w', 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
                    level=logging.INFO)

# Lendo variáveis de ambiente
load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE")
AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")
LOCAL_FILE_PATH = os.getenv("LOCAL_FILE_PATH")
BUCKET_DESTINATION_PATH = os.getenv("BUCKET_DESTINATION_PATH")
FILE_NAME = os.getenv("FILE_NAME")

logging.info(f"Variáveis de ambiente lidas.")

df = pl.read_csv(
    LOCAL_FILE_PATH,
    separator='|',
    null_values='\\N'
)

logging.info(f"DataFrame carregado com sucesso. Tamanho estimado: {df.estimated_size('mb'):.2f} MB")

df_horror = df.filter(
    pl.col('genero').str.contains("(?i)Horror")
)

buffer = io.BytesIO()
df_horror.write_csv(buffer)
buffer.seek(0)

logging.info(f"DataFrame filtrado salvo em um buffer de memória com tamanho: {buffer.getbuffer().nbytes / (1024*1024):.2f} MB")

# Inicializando sessão S3
session = boto3.Session(profile_name=AWS_PROFILE)
s3 = session.client("s3")

# Destino do arquivo dentro do bucket
# /Raw/Local/CSV/YYYY/MM/DD/movies.csv
today = datetime.today()
year = today.year
month = f"{today.month:02d}"
day = f"{today.day:02d}"

object_key = f"{BUCKET_DESTINATION_PATH}{year}/{month}/{day}/{FILE_NAME}"

print(object_key)

# Enviar para o S3
s3.put_object(
    Bucket=S3_BUCKET_NAME,
    Key=object_key,
    Body=buffer.getvalue()
)
logging.info(f"DataFrame exportado para s3://{S3_BUCKET_NAME}/{object_key}")

logging.info(f"Execução finalizada com êxito.")
