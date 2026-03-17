import os
import requests
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# ---------- CONEXÃO DB ----------
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
cur = conn.cursor()

# ---------- HEADERS ----------
headers = {
    "X-RapidAPI-Key": os.getenv("API_KEY"),
    "X-RapidAPI-Host": "cost-of-living-and-prices.p.rapidapi.com"
}

# ---------- 1. BUSCAR CIDADES ----------
cities_url = "https://cost-of-living-and-prices.p.rapidapi.com/cities"

response = requests.get(cities_url, headers=headers, timeout=10)
data = response.json()

# A API pode retornar dict ou list
if isinstance(data, dict):
    cities_list = data.get("cities", [])
else:
    cities_list = data

cities = [
    c for c in cities_list
    if c.get("city_name") in ["Porto Alegre", "Belo Horizonte","Florianópolis"]
][:3]

# limita a 3 cidades para evitar o limite gratuito da API e realizar o consumo de maneira ordenada

# ---------- 2. BUSCAR PREÇOS POR CIDADE ----------
prices_url = "https://cost-of-living-and-prices.p.rapidapi.com/prices"

for city in cities:
    params = {"city_id": city["city_id"]}
    responsePrice = requests.get(
        prices_url,
        headers=headers,
        params=params,
        timeout=10
    )

    if responsePrice.status_code != 200:
        print(
        f"Erro na cidade {city['city_name']} | "
        f"Status: {responsePrice.status_code} | "
        f"Resposta: {responsePrice.text}"
        )
        continue

    data1 = responsePrice.json()

    # preços vêm dentro da chave "prices"
    prices = data1["prices"]

    for item in prices:
        cur.execute("""
            INSERT INTO city_costs
            (city_id, city_name, country_name, item_name, price, currency)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (city_id, item_name) 
            DO UPDATE SET 
                price = EXCLUDED.price,
                currency = EXCLUDED.currency;
        """, (
            city["city_id"],
            city["city_name"],
            city["country_name"],
            item.get("item_name"),
            item.get("avg"),
            item.get("currency_code")
        ))


    print(f"Dados inseridos: {city['city_name']}")

conn.commit()
cur.close()
conn.close()

print("ETL finalizado com sucesso!")

