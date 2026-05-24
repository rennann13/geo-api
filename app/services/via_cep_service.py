import requests
from fastapi import HTTPException

def buscar_cep_viacep(cep: str):
    url = f'https://viacep.com.br/ws/{cep}/json/'

    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail='Erro na conexão com viacep'
        )

    data = response.json()

    if "erro" in data:
        raise HTTPException(
            status_code=404,
            detail="CEP não encontrado"
        )

    return data