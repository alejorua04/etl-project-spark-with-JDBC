import logging
from src.database import get_connection
from pathlib import Path
from src.config import(
    db_host,
    db_user,
    db_password,
    db_name
)

path = Path(__file__).resolve().parent.parent

def load(df):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        create_sql = (path / 'sql' / 'create_tables.sql').read_text()
        cursor.execute(create_sql)

        cursor.execute('TRUNCATE TABLE stg_users;')

        conn.commit()

        jdbc_url = f"jdbc:postgresql://{db_host}:5432/{db_name}"

        properties = {
            'user': db_user,
            'password': db_password,
            'driver': "org.postgresql.Driver"
        }

        df.write.jdbc(
            url = jdbc_url,
            table = 'stg_users',
            mode = 'append',
            properties = properties
        )

        transform_sql = (path / 'sql' / 'transform_users.sql').read_text()
        cursor.execute(transform_sql)

        logging.info("Loaded data into stg_users")
        conn.commit()

    except Exception as e:

        conn.rollback()
        logging.exception(f'Error loading data: {e}')

    finally:

        cursor.close()
        conn.close()