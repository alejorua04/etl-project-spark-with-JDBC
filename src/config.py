import os

db_host = os.getenv('DB_HOST', 'localhost')
db_user = os.getenv('DB_USER', 'mi_usuario')
db_password = os.getenv('DB_PASSWORD', 'mi_password')
db_name = os.getenv('DB_NAME', 'etl_database')