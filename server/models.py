from pydantic import BaseModel

class Edital(BaseModel):
    id: str
    orgao: str
    objeto: str
    modalidade: str
    dataPublicacao: str
    link: str
