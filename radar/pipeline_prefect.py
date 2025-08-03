from prefect import flow, task
from ingestao import coletar_filmes_populares_selenium
from transformacao import transformar_dados
from carga import carregar_dados

@task 
def tarefa_ingestao():
    coletar_filmes_populares_selenium()

@task 
def tarefa_transformacao():
    transformar_dados()

@task 
def tarefa_carga():
    carregar_dados()

@flow(name="Pipeline de Dados do IMDb")
def pipeline_prefect():
    print ("🚀 Iniciando pipeline de dados do IMDb...\n")
    tarefa_ingestao()
    tarefa_transformacao()
    tarefa_carga()

if __name__ == "__main__":
    pipeline_prefect()