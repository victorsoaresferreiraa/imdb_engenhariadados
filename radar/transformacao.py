import json
import pandas as pd
import os
import re

def limpar_nota(nota_str):
    if not nota_str:
        return None
    nota_limpa = re.sub(r"\n.*", "", nota_str)
    nota_limpa = re.sub(r"\(.*\)", "", nota_limpa)
    nota_limpa = nota_limpa.strip()
    nota_limpa = nota_limpa.replace(",", ".")
    try:
        return float(nota_limpa)
    except:
        return None

def transformar_dados():
    caminho_entrada = "dados/imdb_filmes.json"
    caminho_saida = "dados/imdb_filmes_tratados.csv"

    with open(caminho_entrada, "r", encoding="utf-8") as f:
        filmes = json.load(f)

    print(f"Número de filmes no JSON: {len(filmes)}")

    df = pd.DataFrame(filmes)

    print("DataFrame inicial:")
    print(df.head())
    print(df.info())

    df = df.dropna(subset=["titulo"])

    df['nota'] = df['nota'].apply(limpar_nota)

    print("Após limpeza da nota:")
    print(df.head())
    print(df.info())

    # Comentando para não perder dados
    # df = df.dropna(subset=["nota"])

    os.makedirs("dados", exist_ok=True)
    df.to_csv(caminho_saida, index=False)

    print(f"✅ Dados transformados e salvos em {caminho_saida}")

if __name__ == "__main__":
    transformar_dados()
