from pydantic import BaseModel, Field
from typing import Literal, Union

class ClienteCreate(BaseModel):
    nome: str
    idade: int = Field(ge=0)
    tempo_cadastrado: int = Field(ge=0)
    username: str
    senha: str


class ClienteUpdateField(BaseModel):
    campo: Literal["nome", "idade", "tempo_cadastrado", "username", "senha"]
    valor: Union[str, int]
