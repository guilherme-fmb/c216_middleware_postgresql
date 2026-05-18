from pydantic import BaseModel


class Aluno(BaseModel):
    id: str
    nome: str
    email: str
    curso: str
    matricula: int


class AlunoCriar(BaseModel):
    nome: str
    email: str
    curso: str


class AlunoAtualizar(BaseModel):
    nome: str | None = None
    email: str | None = None
