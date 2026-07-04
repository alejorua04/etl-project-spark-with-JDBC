import logging
from src.database import get_connection
from pathlib import Path

path = Path(__file__).resolve().parent.parent

def load(df):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        create_sql = (path / 'sql' / 'create_tables.sql').read_text()
        cursor.execute(create_sql)

        cursor.execute('TRUNCATE TABLE stg_users;')

        rows = [tuple(row) for row in df.collect()]
        cursor.executemany("""
            INSERT INTO stg_users(
                id,
                name,
                username,
                email,
                address_street,
                address_suite ,
                address_city,
                address_zipcode,
                address_geo_lat,
                address_geo_lng,
                phone,
                website,
                company_name,
                company_catchPhrase,
                company_bs               
            )
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);
        """,
        rows)

        transform_sql = (path / 'sql' / 'transform_users.sql').read_text()
        cursor.execute(transform_sql)

        logging.info(f'Loaded {len(rows)} rows')
        conn.commit()

    except Exception as e:

        conn.rollback()
        logging.exception(f'Error loading data: {e}')

    finally:

        cursor.close()
        conn.close()