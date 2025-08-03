import json
import requests
from datetime import datetime

def scrape_imdb():
    # Aqui você colocaria seu código real de scraping
    # Vou simular retornando um dicionário
    data = {
        "movies": [
            {"title": "Inception", "year": 2010, "rating": 8.8},
            {"title": "The Matrix", "year": 1999, "rating": 8.7},
        ],
        "scraped_at": datetime.utcnow().isoformat()
    }
    # Salvar json local
    with open('/opt/airflow/data/imdb_raw.json', 'w') as f:
        json.dump(data, f)
    print("Scraping finalizado e salvo em imdb_raw.json")
    return '/opt/airflow/data/imdb_raw.json'

def process_data(json_path):
    with open(json_path, 'r') as f:
        data = json.load(f)

    # Exemplo de processamento: filtrar filmes com nota > 8.7
    filtered = [m for m in data['movies'] if m['rating'] > 8.7]

    # Salvar o resultado processado
    with open('/opt/airflow/data/imdb_filtered.json', 'w') as f:
        json.dump(filtered, f)
    print("Processamento finalizado e salvo em imdb_filtered.json")
    return '/opt/airflow/data/imdb_filtered.json'

def save_to_db_or_storage(processed_path):
    # Aqui você poderia salvar em banco ou upload para S3 etc
    # Por enquanto só imprime um resumo
    with open(processed_path, 'r') as f:
        data = json.load(f)
    print(f"Dados para salvar: {data}")
    print("Salvamento simulado concluído.")

if __name__ == '__main__':
    raw_json = scrape_imdb()
    processed_json = process_data(raw_json)
    save_to_db_or_storage(processed_json)
