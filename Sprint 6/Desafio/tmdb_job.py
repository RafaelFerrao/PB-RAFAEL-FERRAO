import sys
import logging
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F

# Setup
args = getResolvedOptions(sys.argv, ["JOB_NAME", "S3_INPUT_PATH", "S3_OUTPUT_PATH"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# Logging padrão do Glue
logger = logging.getLogger()
logger.setLevel(logging.INFO)

input_path = args["S3_INPUT_PATH"]  
output_path = args["S3_OUTPUT_PATH"]

logger.info(f"Iniciando leitura dos arquivos JSON de {input_path}...")

# Leitura
df_raw = (
    spark.read
        .option("recursiveFileLookup", "true")
        .option("multiLine", "true")
        .option("mode", "FAILFAST")
        .json(input_path)
)

total_raw = df_raw.count()
logger.info(f"Leitura concluída. Total de registros brutos: {total_raw}")


def extract_partitions(df):
    """Extrai colunas year, month e day a partir do caminho S3 de origem."""
    print(df.withColumn("input_file", F.input_file_name()))
    
    return (
        df.withColumn("input_file", F.input_file_name())
          .withColumn("year", F.regexp_extract(F.col("input_file"), r"/(\d{4})/\d{2}/\d{2}/", 1))
          .withColumn("month", F.regexp_extract(F.col("input_file"), r"/\d{4}/(\d{2})/\d{2}/", 1))
          .withColumn("day", F.regexp_extract(F.col("input_file"), r"/\d{4}/\d{2}/(\d{2})/", 1))
          .drop("input_file")
    )

df_with_partitions = extract_partitions(df_raw)
logger.info("Data de ingestão extraída a partir dos caminhos dos arquivos.")

# Ajuste de estrutura e tipos de colunas
df_trusted = (
    df_with_partitions
        .withColumn("cast", F.col("credits.cast"))
        .withColumn("crew", F.col("credits.crew"))
        .drop("credits")
        .withColumn("release_date", F.to_date("release_date", "yyyy-MM-dd"))
        .withColumn("revenue", F.col("revenue").cast("long"))
        .withColumn("budget", F.col("budget").cast("long"))
)

logger.info("Estrutura ajustada e tipos de dados convertidos.")

df_trusted = df_trusted.repartition("year", "month", "day")

# Escrita na camada Trusted
logger.info(f"Salvando dados particionados em {output_path}...")

(
    df_trusted.write.mode("overwrite")
    .partitionBy("year", "month", "day")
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
