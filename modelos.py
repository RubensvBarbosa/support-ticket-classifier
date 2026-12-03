from typing import Literal
from pydantic import BaseModel, Field

Categoria = Literal["faturamento", "tecnico", "conta", "outro"]


class Classificacao(BaseModel):
    categoria: Categoria
    urgencia: int = Field(ge=1, le=5)
    resumo: str = Field(max_length=120)

class PedidoSuporte(BaseModel):
    id: int
    texto: str = Field(max_length=120)
    email_cliente: str = Field(max_length=25)