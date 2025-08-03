import requests

url = "https://www.imdb.com/chart/moviemeter/"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)

with open("pagina_imdb.html", "w", encoding="utf-8") as f:
    f.write(response.text)
print("Página salva em pagina_imdb.html")
