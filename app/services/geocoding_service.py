import requests
from fastapi import HTTPException

def buscar_coordenadas_endereco(endereco: str):
    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": endereco,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "geo-api-python/1.0"
    }

    response = requests.get(url, params=params, headers=headers)

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail="Erro ao consultar serviço de geolocalização"
        )

    data = response.json()

    if not data:
        raise HTTPException(
            status_code=404,
            detail="Não foi possível encontrar coordenadas para esse endereço"
        )

    resultado = data[0]

    return {
        "latitude": float(resultado.get("lat")),
        "longitude": float(resultado.get("lon")),
        "endereco_formatado": resultado.get("display_name")
    }



