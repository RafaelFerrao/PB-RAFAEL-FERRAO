FROM jupyter/all-spark-notebook

# Copie os arquivos locais para o diretório de trabalho do contêiner
COPY --chown=${NB_UID}:${NB_GID} . /home/${NB_USER}/work/

# Defina o diretório de trabalho padrão
WORKDIR /home/${NB_USER}/work/

EXPOSE 8888