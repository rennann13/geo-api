from fastapi import HTTPException

def limpar_e_validar_cep(cep: str) -> str:
    cep_limpo = cep.replace("-", "").replace(".", "").replace(" ", "")

    if not cep_limpo.isdigit():
        raise HTTPException(
            status_code=400,
            detail="Use apenas números no CEP"
        )

    if len(cep_limpo) != 8:
        raise HTTPException(
            status_code=400,
            detail="CEP inválido. O CEP deve conter 8 dígitos."
        )

    return cep_limpo