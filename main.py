from fastapi import FastAPI
import requests

app = FastAPI()

# Tus IDs de afiliado
AMAZON_TAG = "comparamx27-20"
ML_ID = "comparamx"

@app.get("/search")
def search_products(q: str):
    results = []

    # ----- Mercado Libre -----
    ml_url = f"https://api.mercadolibre.com/sites/MLM/search?q={q}"
    ml_resp = requests.get(ml_url).json()
    for item in ml_resp["results"][:5]:  # Solo primeros 5 productos
        results.append({
            "title": item["title"],
            "price": item["price"],
            "image": item["thumbnail"],
            "link": f"{item['permalink']}?matt_tool={ML_ID}&matt_word={q}"
        })

    # ----- Amazon (placeholder, API real necesita clave) -----
    results.append({
        "title": f"{q} en Amazon",
        "price": "Consultar",
        "image": "https://via.placeholder.com/150",
        "link": f"https://www.amazon.com.mx/s?k={q}&tag={AMAZON_TAG}"
    })

    return {"products": results}
