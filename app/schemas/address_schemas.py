from pydantic import BaseModel
from typing import Optional, List

class AddressResponse(BaseModel):
    cep: str
    logradouro: str
    bairro: str
    cidade: str
    estado: str
    uf: str
    ddd: str

class AddressWithCoordinatesResponse(AddressResponse):
    latitude: float
    longitude: float
    endereco_formatado: str

class PlaceAddress(BaseModel):
    rua: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None

class NearbyPlaceResponse(BaseModel):
    nome: str
    tipo: str
    latitude: float
    longitude: float
    endereco: PlaceAddress

class NearbyPlacesByCepResponse(BaseModel):
    cep: str
    cidade: str
    uf: str
    latitude_origem: float
    longitude_origem: float
    tipo_busca: str
    raio_metros: int
    total_resultados: int
    locais: List[NearbyPlaceResponse]