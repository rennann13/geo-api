import requests
from fastapi import HTTPException

def buscar_locais_proximos(latitude: float, longitude: float, tipo: str, raio: int = 1000):
    url = "https://overpass-api.de/api/interpreter"

    headers = {
        "User-Agent": "geo-api-python/1.0",
        "Accept": "application/json",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    query = f"""
    [out:json];
    (
        node["amenity"="{tipo}"](around:{raio},{latitude},{longitude});
        way["amenity"="{tipo}"](around:{raio},{latitude},{longitude});
        relation["amenity"="{tipo}"](around:{raio},{latitude},{longitude});
    );
    out center 20;
    """

    try:
        response = requests.post(
            url,
            data={"data": query},
            headers=headers,
            timeout=30
        )
    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="Tempo excedido ao consultar locais próximos"
        )
    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=500,
            detail=f"Erro de conexão ao consultar locais próximos: {str(error)}"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail={
                "mensagem": "Erro ao consultar locais próximos",
                "status_code": response.status_code,
                "resposta": response.text[:500],
                "query_enviada": query
            }
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail={
                "mensagem": "Erro ao consultar locais próximos",
                "status_code": response.status_code,
                "resposta": response.text[:500]
            }
        )

    data = response.json()

    locais = []

    for item in data.get("elements", []):
        tags = item.get("tags", {})

        lat = item.get("lat")
        lon = item.get("lon")

        if lat is None or lon is None:
            center = item.get("center", {})
            lat = center.get("lat")
            lon = center.get("lon")

        if lat is None or lon is None:
            continue

        locais.append({
            "nome": tags.get("name", "Nome não informado"),
            "tipo": tipo,
            "latitude": lat,
            "longitude": lon,
            "endereco": {
                "rua": tags.get("addr:street"),
                "numero": tags.get("addr:housenumber"),
                "bairro": tags.get("addr:suburb"),
                "cidade": tags.get("addr:city")
            }
        })


    return locais