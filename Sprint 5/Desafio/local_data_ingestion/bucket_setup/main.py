import boto3
import logging
from dotenv import load_dotenv
import os

# Configurando logger
logging.basicConfig(filename='logs/create_bucket.log', 
                    filemode='w', 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
                    level=logging.INFO)

# Lendo variáveis de ambiente
load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE")
AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

logging.info(f"Variáveis de ambiente lidas.")


session = boto3.Session(profile_name=AWS_PROFILE)
s3 = session.client("s3")

logging.info(f"Sessão S3 iniciada.")

# Criar bucket
if AWS_REGION == "us-east-1":
    s3.create_bucket(Bucket=S3_BUCKET_NAME)
else:
    s3.create_bucket(
        Bucket=S3_BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": AWS_REGION}
    )

logging.info(f"Bucket {S3_BUCKET_NAME} criado com sucesso.")

# Cria a estrutura de pastas
folders_str = os.getenv("S3_FOLDERS")
folders = folders_str.split(",") if folders_str else []

if folders:
    for folder in folders:
        s3.put_object(Bucket=S3_BUCKET_NAME, Key=folder)
        logging.info(f"Criada pasta {folder}")

logging.info(f"Execução finalizada com êxito.")
