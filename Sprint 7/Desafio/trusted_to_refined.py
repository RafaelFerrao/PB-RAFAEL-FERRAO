import sys
import logging
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from pyspark.sql.types import (
    IntegerType, DateType, StringType, StructType
)

# Glue Job init
args = getResolvedOptions(sys.argv, [
    "JOB_NAME",
    "TRUSTED_S3_PATH",
    "REFINED_S3_PATH",
    "DATABASE_NAME",
    "OUTPUT_FORMAT"
])

# variaveis de ambiente
TRUSTED_S3_PATH = args["TRUSTED_S3_PATH"]
REFINED_S3_PATH = args["REFINED_S3_PATH"]
DATABASE_NAME = args["DATABASE_NAME"]
OUTPUT_FORMAT = args["OUTPUT_FORMAT"]

# setup
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def read_trusted_data():
    logger.info(f"Lendo dados Trusted em: {TRUSTED_S3_PATH}")

    df = spark.read \
        .option("ignoreMissingFiles", "true") \
        .option("ignoreCorruptFiles", "true") \
        .parquet(TRUSTED_S3_PATH)

    df.printSchema()
    return df


def write_dataframe_s3(df_input, table_name, path_suffix, partition_keys=None, coalesce_num=None):
    """
    escreve df_input em REFINED_S3_PATH/path_suffix e cria/atualiza tabela DATABASE_NAME.table_name
    """
    if df_input.rdd.isEmpty():
        logger.warning(f"Aviso: {table_name} está vazio e não será escrito.")
        return

    output_path = f"{REFINED_S3_PATH.rstrip('/')}/{path_suffix.rstrip('/')}/"
    df_to_write = df_input

    if coalesce_num and isinstance(coalesce_num, int):
        df_to_write = df_to_write.coalesce(coalesce_num)

    # garante que o database existe
    spark.sql(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME}")

    writer = df_to_write.write.mode("overwrite").format(OUTPUT_FORMAT).option("path", output_path)
    if partition_keys:
        writer = writer.partitionBy(*partition_keys)

    # saveAsTable cria/atualiza a tabela no Data Catalog quando executado no Glue
    writer.saveAsTable(f"{DATABASE_NAME}.{table_name}")

    logger.info(f"Escreveu {table_name} em {output_path} e registrou no Glue Data Catalog.")


def safe_from_json(df_in, colname, json_schema_str):
    """Se a coluna existir como string, converte de JSON para estrutura/array utilizando o schema string."""
    if colname in df_in.columns and isinstance(df_in.schema[colname].dataType, StringType):
        return df_in.withColumn(colname, F.from_json(F.col(colname), json_schema_str))
    return df_in


def show_table_preview(table_name, limit=5):
    """Exibe primeiras linhas da tabela no catálogo, se existir."""
    full_table_name = f"{DATABASE_NAME}.{table_name}"
    try:
        logger.info(f"Preview: {full_table_name}")
        spark.read.table(full_table_name).show(limit, truncate=False)
    except Exception as e:
        logger.warning(f"Não foi possível ler a tabela {full_table_name}. Erro: {e}")


def run_glue_etl():
    df = read_trusted_data()

    # release_date -> date + release_year
    if 'release_date' in df.columns:
        df = df.withColumn('release_date', F.to_date('release_date', 'yyyy-MM-dd'))
        df = df.withColumn('release_year', F.year('release_date').cast(IntegerType()))
    else:
        df = df.withColumn('release_date', F.lit(None).cast(DateType()))
        df = df.withColumn('release_year', F.lit(None).cast(IntegerType()))

    # tratamento de nulos em colunas numéricas
    numeric_cols = ['budget', 'revenue', 'runtime', 'vote_count', 'popularity', 'vote_average']
    for col in numeric_cols:
        if col in df.columns:
            df = df.withColumn(col, F.coalesce(F.col(col), F.lit(0)))

    # parsing JSONs (se vierem como strings)
    df = safe_from_json(df, 'genres', "array<struct<id:int,name:string>>")
    df = safe_from_json(df, 'production_companies', "array<struct<id:int,name:string,origin_country:string>>")
    df = safe_from_json(df, 'production_countries', "array<struct<iso_3166_1:string,name:string>>")
    df = safe_from_json(df, 'spoken_languages', "array<struct<iso_639_1:string,name:string>>")
    df = safe_from_json(df, 'cast', "array<struct<adult:boolean,cast_id:int,character:string,credit_id:string,gender:int,id:int,name:string,order:int,original_name:string,popularity:double,profile_path:string,known_for_department:string>>")
    df = safe_from_json(df, 'crew', "array<struct<adult:boolean,credit_id:string,known_for_department:string,gender:int,id:int,job:string,department:string,name:string,original_name:string,popularity:double,profile_path:string>>")
    df = safe_from_json(df, 'belongs_to_collection', "struct<id:int,name:string,poster_path:string,backdrop_path:string>")

    # -------- MODELAGEM --------

    # dim_date
    dim_date_df = (
        df.select('release_date')
          .where(F.col('release_date').isNotNull())
          .dropDuplicates()
          .withColumn('date_id', F.date_format('release_date', 'yyyyMMdd').cast(IntegerType()))
          .withColumn('date', F.col('release_date'))
          .withColumn('year', F.year('release_date'))
          .withColumn('month', F.month('release_date'))
          .withColumn('day', F.dayofmonth('release_date'))
          .withColumn('quarter', F.quarter('release_date'))
          .withColumn('day_of_week', F.date_format('release_date', 'EEEE'))
          .drop('release_date')
    )

    if 'release_date' in df.columns:
        date_key_df = dim_date_df.select(F.col('date').alias('release_date'), 'date_id')
        df = df.join(date_key_df, ['release_date'], 'left')
    else:
        df = df.withColumn('date_id', F.lit(None).cast(IntegerType()))

    # fact_movies
    fact_cols = ['id', 'budget', 'revenue', 'popularity', 'vote_average', 'vote_count', 'runtime', 'release_year', 'date_id']
    fact_movies_df = df.select(*[c for c in fact_cols if c in df.columns]).withColumnRenamed('id', 'movie_id')
    
    if 'budget' in fact_movies_df.columns and 'revenue' in fact_movies_df.columns:
        fact_movies_df = fact_movies_df.withColumn('profit', F.col('revenue') - F.col('budget'))

    # dim_movie (languages/countries viram arrays) (collection vira atributo)
    dim_movie_cols = ['id','title','original_title','tagline','overview','homepage','status','adult','video','original_language','release_year']
    dim_movie_existing = [c for c in dim_movie_cols if c in df.columns]
    dim_movie_select_cols = [F.col(c) for c in dim_movie_existing]
    
    if 'belongs_to_collection' in df.columns:
        dim_movie_select_cols.extend([
            F.col('belongs_to_collection.id').alias('collection_id'),
            F.col('belongs_to_collection.name').alias('collection_name')
        ])
    if 'spoken_languages' in df.columns:
        dim_movie_select_cols.append(F.col('spoken_languages.name').alias('languages'))
    if 'production_countries' in df.columns:
        dim_movie_select_cols.append(F.col('production_countries.name').alias('countries'))

    dim_movie_df = (
        df.select(*dim_movie_select_cols)
          .withColumnRenamed('id','movie_id')
          .withColumn('title', F.coalesce(F.col('title'), F.lit('N/A')))
          .withColumn('tagline', F.coalesce(F.col('tagline'), F.lit('N/A')))
          .withColumn('overview', F.coalesce(F.col('overview'), F.lit('N/A')))
          .dropDuplicates(['movie_id'])
    )

    # --- dim_genre / bridge_movie_genre ---
    if 'genres' in df.columns:
        gen_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('genres').alias('genre')) \
                   .select('movie_id', F.col('genre.id').alias('genre_id'), F.col('genre.name').alias('genre_name'))
        dim_genre_df = gen_df.where(F.col('genre_id').isNotNull()).select('genre_id','genre_name') \
                             .withColumn('genre_name', F.coalesce(F.col('genre_name'), F.lit('N/A Genre'))) \
                             .dropDuplicates(['genre_id'])
        bridge_movie_genre_df = gen_df.where(F.col('genre_id').isNotNull()).select('movie_id','genre_id').dropDuplicates()
    else:
        dim_genre_df = spark.createDataFrame([], StructType([]))
        bridge_movie_genre_df = spark.createDataFrame([], StructType([]))

    # --- dim_company / bridge_movie_company ---
    if 'production_companies' in df.columns:
        pc_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('production_companies').alias('company')) \
                  .select('movie_id', F.col('company.id').alias('company_id'), F.col('company.name').alias('company_name'), F.col('company.origin_country').alias('origin_country'))
        dim_company_df = pc_df.where(F.col('company_id').isNotNull()).select('company_id','company_name','origin_country') \
                                .withColumn('company_name', F.coalesce(F.col('company_name'), F.lit('N/A Company'))) \
                                .withColumn('origin_country', F.coalesce(F.col('origin_country'), F.lit('N/A'))) \
                                .dropDuplicates(['company_id'])
        bridge_movie_company_df = pc_df.where(F.col('company_id').isNotNull()).select('movie_id','company_id').dropDuplicates()
    else:
        dim_company_df = spark.createDataFrame([], StructType([]))
        bridge_movie_company_df = spark.createDataFrame([], StructType([]))

    # --- dim_cast / bridge_cast ---
    if 'cast' in df.columns:
        cast_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('cast').alias('c')) \
                    .select(
                        'movie_id',
                        F.col('c.id').alias('cast_id'),
                        F.col('c.character').alias('character'),
                        F.col('c.order').alias('cast_order'),
                        F.col('c.name').alias('cast_name'),
                        F.col('c.original_name').alias('original_name'),
                        F.col('c.gender').alias('gender'),
                        F.col('c.adult').alias('adult'),
                        F.col('c.popularity').alias('popularity'),
                        F.col('c.known_for_department').alias('known_for_department')
                    )
        valid_cast_df = cast_df.where(F.col('cast_id').isNotNull())
        dim_cast_df = valid_cast_df.select('cast_id','cast_name','original_name','gender','adult','popularity','known_for_department') \
                                     .dropDuplicates(['cast_id'])
        bridge_cast_df = valid_cast_df.select('movie_id','cast_id','character','cast_order')
    else:
        dim_cast_df = spark.createDataFrame([], StructType([]))
        bridge_cast_df = spark.createDataFrame([], StructType([]))

    # --- dim_crew / bridge_crew ---
    if 'crew' in df.columns:
        crew_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('crew').alias('c')) \
                    .select(
                        'movie_id',
                        F.col('c.id').alias('crew_id'),
                        F.col('c.name').alias('crew_name'),
                        F.col('c.original_name').alias('original_name'),
                        F.col('c.gender').alias('gender'),
                        F.col('c.adult').alias('adult'),
                        F.col('c.popularity').alias('popularity'),
                        F.col('c.known_for_department').alias('known_for_department'),
                        F.col('c.job').alias('job'),
                        F.col('c.department').alias('department')
                    )
        # O crew_id pode não ser nulo, mas ser 0 ou duplicado, vamos filtrar por nulo
        valid_crew_df = crew_df.where(F.col('crew_id').isNotNull())
        dim_crew_df = valid_crew_df.select('crew_id','crew_name','original_name','gender','adult','popularity','known_for_department') \
                                   .dropDuplicates(['crew_id'])
        bridge_crew_df = valid_crew_df.select('movie_id','crew_id','job','department')
    else:
        dim_crew_df = spark.createDataFrame([], StructType([]))
        bridge_crew_df = spark.createDataFrame([], StructType([]))

    # -------- Escrita das tabelas no S3 / Data Catalog --------
    # dimensões simples
    write_dataframe_s3(dim_date_df, 'dim_date', 'dim_date', coalesce_num=1)
    write_dataframe_s3(dim_movie_df, 'dim_movie', 'dim_movie', partition_keys=['release_year'])
    # fato
    write_dataframe_s3(fact_movies_df, 'fact_movies', 'fact_movies', partition_keys=['release_year'])

    # dimensões e bridges adicionais
    write_dataframe_s3(dim_genre_df, 'dim_genre', 'dim_genre', coalesce_num=1)
    write_dataframe_s3(bridge_movie_genre_df, 'bridge_movie_genre', 'bridge_movie_genre', coalesce_num=1)

    write_dataframe_s3(dim_company_df, 'dim_company', 'dim_company', coalesce_num=1)
    write_dataframe_s3(bridge_movie_company_df, 'bridge_movie_company', 'bridge_movie_company', coalesce_num=1)

    write_dataframe_s3(dim_cast_df, 'dim_cast', 'dim_cast', coalesce_num=1)
    write_dataframe_s3(bridge_cast_df, 'bridge_cast', 'bridge_cast', coalesce_num=1)

    write_dataframe_s3(dim_crew_df, 'dim_crew', 'dim_crew', coalesce_num=1)
    write_dataframe_s3(bridge_crew_df, 'bridge_crew', 'bridge_crew', coalesce_num=1)

    logger.info("ETL finalizado com sucesso")

    # -------- Previews das tabelas criadas --------
    preview_tables = [
        'dim_date', 'dim_movie', 'fact_movies',
        'dim_genre', 'bridge_movie_genre',
        'dim_company', 'bridge_movie_company',
        'dim_cast', 'bridge_cast',
        'dim_crew', 'bridge_crew'
    ]
    for t in preview_tables:
        show_table_preview(t, limit=5)

    job.commit()


if __name__ == "__main__":
    run_glue_etl()
