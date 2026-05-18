from app.db.connection import get_connection


class AlunoService:

    async def listar(self):
        conn = await get_connection()
        try:
            linhas = await conn.fetch("SELECT * FROM alunos ORDER BY id")
            return [dict(linha) for linha in linhas]
        finally:
            await conn.close()

    async def buscar_por_id(self, aluno_id: str):
        conn = await get_connection()
        try:
            linha = await conn.fetchrow(
                "SELECT * FROM alunos WHERE id=$1", aluno_id
            )
            return dict(linha) if linha else None
        finally:
            await conn.close()

    async def criar(self, aluno_data):
        conn = await get_connection()
        try:
            curso = aluno_data.curso.upper()

            linha_contador = await conn.fetchrow(
                "SELECT proxima_matricula FROM contadores WHERE curso=$1", curso
            )

            if linha_contador:
                matricula = linha_contador["proxima_matricula"]
                await conn.execute(
                    "UPDATE contadores SET proxima_matricula=$1 WHERE curso=$2",
                    matricula + 1, curso
                )
            else:
                matricula = 1
                await conn.execute(
                    "INSERT INTO contadores (curso, proxima_matricula) VALUES ($1, $2)",
                    curso, 2
                )

            aluno_id = f"{curso}{matricula}"

            linha = await conn.fetchrow(
                "INSERT INTO alunos (id, nome, email, curso, matricula) VALUES ($1, $2, $3, $4, $5) RETURNING *",
                aluno_id, aluno_data.nome, aluno_data.email, curso, matricula
            )
            return dict(linha)
        finally:
            await conn.close()

    async def atualizar(self, aluno_id: str, aluno_data):
        conn = await get_connection()
        try:
            aluno_existente = await conn.fetchrow(
                "SELECT * FROM alunos WHERE id=$1", aluno_id
            )
            if not aluno_existente:
                return None

            nome = aluno_data.nome if aluno_data.nome is not None else aluno_existente["nome"]
            email = aluno_data.email if aluno_data.email is not None else aluno_existente["email"]

            linha = await conn.fetchrow(
                "UPDATE alunos SET nome=$1, email=$2 WHERE id=$3 RETURNING *",
                nome, email, aluno_id
            )
            return dict(linha) if linha else None
        finally:
            await conn.close()

    async def deletar(self, aluno_id: str):
        conn = await get_connection()
        try:
            resultado = await conn.execute(
                "DELETE FROM alunos WHERE id=$1", aluno_id
            )
            return resultado == "DELETE 1"
        finally:
            await conn.close()

    async def resetar(self):
        conn = await get_connection()
        try:
            await conn.execute("DELETE FROM alunos")
            await conn.execute("DELETE FROM contadores")
        finally:
            await conn.close()
