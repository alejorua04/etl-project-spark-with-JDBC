import logging
import psycopg2
import time
from src.config import(
    db_host,
    db_user,
    db_password,
    db_name
)

def get_connection():

    retries = 5

    while retries > 0:

        try:

            conn = psycopg2.connect(
                host = db_host,
                database = db_name,
                user = db_user,
                password = db_password
            )
            logging.info('Connected successfully to PostgreSQL')
            return conn
        
        except psycopg2.OperationalError:

            retries -= 1
            logging.warning(f'PostgreSQL is not ready yet. Retrying in 3 seconds... {retries} retries left')
            time.sleep(3)

    raise Exception('Could not connect to PostgreSQL after multiple attempts')