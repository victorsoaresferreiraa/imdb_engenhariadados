import os
import json
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


def coletar_filmes_populares_selenium():
    options = webdriver.ChromeOptions()
    # Remova o headless temporariamente para ver o navegador abrindo:
    # options.add_argument("--headless")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    url = "https://www.imdb.com/chart/moviemeter/"
    driver.get(url)
    time.sleep(3)

    filmes = []

    try:
        linhas = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

        for linha in linhas:
            try:
                titulo = linha.find_element(By.CSS_SELECTOR, "h3").text
                link = linha.find_element(By.TAG_NAME, "a").get_attribute("href")
                try:
                    nota = linha.find_element(By.CSS_SELECTOR, ".ratingGroup--imdb-rating").text
                except:
                    nota = "Sem nota"
                filmes.append({
                    "titulo": titulo,
                    "nota": nota,
                    "link": link
                })
            except Exception as e:
                continue

    except Exception as erro:
        print("❌ Erro ao coletar os filmes:", erro)

    os.makedirs("dados", exist_ok=True)

    with open("dados/imdb_filmes.json", "w", encoding="utf-8") as f:
        json.dump(filmes, f, indent=4, ensure_ascii=False)

    print(f"✅ {len(filmes)} filmes salvos em dados/imdb_filmes.json")

    driver.quit()



# VERIFIQUE SE VOCÊ TEM ISSO AQUI EMBAIXO:
if __name__ == "__main__":
    print("Rodando ingestão...")
    coletar_filmes_populares_selenium()