from fastapi import APIRouter
from app.services.via_cep_service import buscar_cep_viacep
from app.services.geocoding_service import buscar_coordenadas_endereco
from app.services.places_service import buscar_locais_proximos
from app.utils.cep_utils import limpar_e_validar_cep
from app.schemas.address_schemas import AddressResponse, AddressWithCoordinatesResponse, NearbyPlacesByCepResponse

router = APIRouter(
    prefix="/enderecos",
    tags=["Enderecos"]
)

@router.get("/{cep}", response_model=AddressResponse)
def buscar_endereco_cep(cep: str):

    cep_validado = limpar_e_validar_cep(cep)

    endereco = buscar_cep_viacep(cep_validado)

    return {
        "cep": endereco.get("cep"),
        "logradouro": endereco.get("logradouro"),
        "bairro": endereco.get("bairro"),
        "cidade": endereco.get("localidade"),
        "estado": endereco.get("estado"),
        "uf": endereco.get("uf"),
        "ddd": endereco.get("ddd")
    }

@router.get("/{cep}/coordenadas", response_model=AddressWithCoordinatesResponse)
def buscar_endereco_com_coordenadas(cep: str):
    cep_validado = limpar_e_validar_cep(cep)

    endereco = buscar_cep_viacep(cep_validado)

    endereco_completo = {
        f"{endereco.get('logradouro')}, "
        f"{endereco.get('bairro')}, "
        f"{endereco.get('localidade')}, "
        f"{endereco.get('uf')}, Brasil"
    }

    coordenadas = buscar_coordenadas_endereco(endereco_completo)

    return {
        "cep": endereco.get("cep"),
        "logradouro": endereco.get("logradouro"),
        "bairro": endereco.get("bairro"),
        "cidade": endereco.get("localidade"),
        "estado": endereco.get("estado"),
        "uf": endereco.get("uf"),
        "ddd": endereco.get("ddd"),
        "latitude": coordenadas.get("latitude"),
        "longitude": coordenadas.get("longitude"),
        "endereco_formatado": coordenadas.get("endereco_formatado")
    }

@router.get("/{cep}/locais-proximos", response_model=NearbyPlacesByCepResponse)
def buscar_locais_proximos_por_cep(cep: str, tipo: str = "pharmacy", raio: int = 1000):
    cep_validado = limpar_e_validar_cep(cep)

    endereco = buscar_cep_viacep(cep_validado)

    endereco_completo = (
        f"{endereco.get('logradouro')}, "
        f"{endereco.get('bairro')}, "
        f"{endereco.get('localidade')}, "
        f"{endereco.get('uf')}, Brasil"
    )

    coordenadas = buscar_coordenadas_endereco(endereco_completo)

    locais = buscar_locais_proximos(
        latitude=coordenadas.get("latitude"),
        longitude=coordenadas.get("longitude"),
        tipo=tipo,
        raio=raio
    )

    return {
        "cep": endereco.get("cep"),
        "cidade": endereco.get("localidade"),
        "uf": endereco.get("uf"),
        "latitude_origem": coordenadas.get("latitude"),
        "longitude_origem": coordenadas.get("longitude"),
        "tipo_busca": tipo,
        "raio_metros": raio,
        "total_resultados": len(locais),
        "locais": locais
    }