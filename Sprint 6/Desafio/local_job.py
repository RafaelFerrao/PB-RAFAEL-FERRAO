import logging
import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

# Setup
args = getResolvedOptions(sys.argv, ["JOB_NAME", "S3_INPUT_PATH", "S3_OUTPUT_PATH"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# Logging do Glue
logger = logging.getLogger()
logger.setLevel(logging.INFO)

input_path = args["S3_INPUT_PATH"]  
output_path = args["S3_OUTPUT_PATH"]

# Definindo schema
schema = StructType([
    StructField("id", StringType(), True),
    StructField("tituloPrincipal", StringType(), True),
    StructField("tituloOriginal", StringType(), True),
    StructField("anoLancamento", IntegerType(), True),
    StructField("tempoMinutos", IntegerType(), True),
    StructField("genero", StringType(), True),
    StructField("notaMedia", DoubleType(), True),
    StructField("numeroVotos", IntegerType(), True),
    StructField("generoArtista", StringType(), True),
    StructField("personagem", StringType(), True),
    StructField("nomeArtista", StringType(), True),
    StructField("anoNascimento", IntegerType(), True),
    StructField("anoFalecimento", IntegerType(), True),
    StructField("profissao", StringType(), True),
    StructField("titulosMaisConhecidos", StringType(), True),
])


logger.info(f"Iniciando leitura dos arquivos CSV de {input_path}...")

# Leitura
df_trusted = spark.read.csv(
    input_path,
    sep=",",
    schema=schema
)

total_regs = df_trusted.count()
logger.info(f"Leitura concluída. Total de registros: {total_regs}")



logger.info(f"Salvando dados em {output_path}...")

(
    df_trusted.write.mode("overwrite")
    .parquet(output_path)
)

logger.info("Dados salvos com sucesso na camada Trusted.")

# Checagem
logger.info("Esquema final do DataFrame:")
df_trusted.printSchema()

logger.info("Amostra de registros:")
df_trusted.show(3, truncate=False)

job.commit()
logger.info("Job finalizado com sucesso.")
