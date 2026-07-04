FROM apache/spark:4.0.1

USER root

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN wget https://jdbc.postgresql.org/download/postgresql-42.7.7.jar \
    -P /opt/spark/jars/

COPY . .

CMD ["/opt/spark/bin/spark-submit", "src/main.py"]