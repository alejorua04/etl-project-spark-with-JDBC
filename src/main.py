import logging
from pathlib import Path
from spark_session import create_spark
from extract import extract
from transform import transform
from load import load

path = Path(__file__).resolve().parent.parent
path_file = path / 'logs' / 'etl.log'

logging.basicConfig(
    filename=path_file,
    level= logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s"
)

def run_etl():

    logging.info('Starting ETL pipeline')

    spark = create_spark()
    data = extract()
    if data is None:

        logging.error('Extraction failed')
        return
    
    df = transform(spark, data)
    load(df)

    logging.info('Finished ETL pipeline')

if __name__== '__main__':

    run_etl()
