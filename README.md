# Projeto de Engenharia de Dados - Pipeline IMDb com Airflow e Docker

Este projeto tem como objetivo criar um pipeline de engenharia de dados para coletar, processar e orquestrar dados de filmes do IMDb utilizando tecnologias como Python, Docker e Apache Airflow.

## Estrutura do projeto

- `/dags/` - DAGs do Airflow (definição dos fluxos de trabalho)
- `/scripts/` - Scripts Python para coleta e processamento dos dados (ex: scraping IMDb)
- `/data/` - Dados brutos e processados (geralmente ignorado no Git)
- `/config/` - Arquivos de configuração do Airflow e do projeto
- `/logs/` - Logs do Airflow (ignorado no Git)
- `docker-compose.yaml` - Configuração do ambiente com Docker e Airflow
- `README.md` - Documentação do projeto
- `.gitignore` - Arquivos e pastas ignoradas no Git

## Tecnologias utilizadas

- Python 3.12
- Docker & Docker Compose
- Apache Airflow (CeleryExecutor, Redis, PostgreSQL)
- Selenium para web scraping IMDb (exemplo)
- PostgreSQL para armazenamento dos dados
- Redis como broker Celery

## Como rodar o projeto

1. Clone o repositório
   docker compose up -d
   http://localhost:8080
   

