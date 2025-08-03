import sqlite3
import pandas as pd 

def carregar_dados():
    caminho_csv = "dados/imdb_filmes_tratados.csv"
    df = pd.read_csv(caminho_csv)

    conn = sqlite3.connect("dados/imdb_filmes.db")
    df.to_sql("filmes_populares", conn, if_exists="replace", index=False)

    print("✅ Dados carregados no banco imdb_filmes.db na tabela filmes_populares")

if __name__ == "__main__":
    carregar_dados()