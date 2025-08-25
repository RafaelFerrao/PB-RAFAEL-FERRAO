import logging
import os
import sys

def setup_logger(logger_name, log_file, level=logging.INFO):
    """
    Configura e retorna um logger que escreve tanto em arquivo quanto no console.

    :param logger_name: Identificador do processo (ex: 'etl', 'job').
    :param log_file: O caminho completo do arquivo de log (ex: '/logs/etl.log').
    :return: Objeto logger configurado.
    """

    logger = logging.getLogger(logger_name)
    logger.setLevel(level)

    if logger.hasHandlers():
        logger.handlers.clear()

    # Formato da mensagem de log
    formatter = logging.Formatter(
        f'[{logger_name.upper()}] %(asctime)s - %(levelname)s - %(message)s'
    )

    # logging escrita em arquivo
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # logging escrita no console
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    return logger