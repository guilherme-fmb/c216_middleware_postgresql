from fastapi import FastAPI
from app.routes.aluno_routes import router as aluno_router

app = FastAPI(
    title="Gerenciador de Alunos",
    description="API para gerenciamento de alunos com PostgreSQL",
    version="1.0.0"
)

app.include_router(aluno_router)


@app.get("/")
def root():
    return {"mensagem": "API funcionando"}
