import requests
import os

palabras = ["vestido", "hilo", "colores"]
os.makedirs("imagenes", exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (compatible; image-downloader/1.0; +https://example.com)"
}

for palabra in palabras:
    # 1. Buscar el artículo
    search_url = "https://es.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "search",
        "srsearch": palabra,
        "format": "json"
    }

    resp = requests.get(search_url, params=params, headers=headers).json()

    if not resp["query"]["search"]:
        print(f"No se encontró artículo para: {palabra}")
        continue

    page_id = resp["query"]["search"][0]["pageid"]

    # 2. Obtener la imagen principal
    image_params = {
        "action": "query",
        "pageids": page_id,
        "prop": "pageimages",
        "pithumbsize": 1000,
        "format": "json"
    }

    img_resp = requests.get(search_url, params=image_params, headers=headers).json()

    page = img_resp["query"]["pages"][str(page_id)]
    if "thumbnail" not in page:
        print(f"No hay imagen para: {palabra}")
        continue

    img_url = page["thumbnail"]["source"]

    # 3. Descargar imagen
    img = requests.get(img_url, headers=headers).content
    filename = f"imagenes/{palabra}.jpg"
    with open(filename, "wb") as f:
        f.write(img)

    print(f"Descargada {filename}")
