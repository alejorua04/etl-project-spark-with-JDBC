import logging
import requests

def extract():

    try:

        response = requests.get('https://jsonplaceholder.typicode.com/users')
        data = response.json()
        logging.info(f'Extracted {len(data)} rows')
        return data
    
    except Exception as e:

        logging.error(f'Could not extract the data: {e}')
        return None