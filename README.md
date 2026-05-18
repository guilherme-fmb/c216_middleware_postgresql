# Atividade 2 - Gerenciador de Alunos com PostgreSQL

API CRUD para gerenciamento de alunos utilizando FastAPI com persistencia em PostgreSQL.

## Funcionalidades

- Cadastrar aluno (POST /api/v1/alunos/)
- Listar todos os alunos (GET /api/v1/alunos/)
- Buscar aluno por ID (GET /api/v1/alunos/{aluno_id})
- Atualizar dados de um aluno (PATCH /api/v1/alunos/{aluno_id})
- Remover um aluno (DELETE /api/v1/alunos/{aluno_id})
- Resetar lista de alunos (DELETE /api/v1/alunos/)

## Atributos do Aluno

- Nome
- E-mail
- Curso (GES, GEC)
- Matricula (gerada automaticamente por curso)
- ID (curso + matricula, ex: GES1, GEC2)

## Como executar

```
docker-compose up
```

## Como rodar os testes

```
docker-compose run --rm tests
```

## Banco de Dados

- PostgreSQL 15
- Dados persistidos em volume Docker
- Inicializacao automatica via init.sql

## Prints

Resultados em imagens no diretório /img.