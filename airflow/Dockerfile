FROM apache/airflow:3.2.2-python3.12

COPY airflow/requirements.txt /requirements.txt

RUN pip install --no-cache-dir \
    "apache-airflow==3.2.2" \
    -r /requirements.txt