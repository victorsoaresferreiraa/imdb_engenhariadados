import ingestao, transformacao, carga

if __name__ == "__main__":
    print("🚀 Iniciando pipeline de dados do IMDb...\n")

    print("🔍 1. Coletando dados com Selenium...")
    ingestao.coletar_filmes_populares_selenium()

    print("🔧 2. Transformando dados com pandas...")
    transformacao.transformar_dados()

    print("📥 3. Carregando dados no SQLite...")
    carga.carregar_dados()

    print("\n✅ Pipeline finalizado com sucesso!")