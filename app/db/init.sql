DROP TABLE IF EXISTS alunos;
DROP TABLE IF EXISTS contadores;

CREATE TABLE contadores (
    curso TEXT PRIMARY KEY,
    proxima_matricula INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE alunos (
    id TEXT PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    curso TEXT NOT NULL,
    matricula INTEGER NOT NULL
);
