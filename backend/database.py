import sqlite3 as sql

db_connection = sql.connect("finanzas.db")
db_connection.execute("PRAGMA foreign_keys = ON")

db_connection.execute("""
    CREATE TABLE IF NOT EXISTS usuario(
        id              INTEGER PRIMARY KEY,
        correo          TEXT NOT NULL UNIQUE,
        password_hash   TEXT NOT NULL,
        fecha_creacion  TEXT NOT NULL DEFAULT CURRENT_DATE,
        pais            TEXT,
        moneda          TEXT NOT NULL
    )
""")

db_connection.execute("""
    CREATE TABLE IF NOT EXISTS categoria(
        id              INTEGER PRIMARY KEY,
        usuario_id      INTEGER NOT NULL,
        nombre          TEXT NOT NULL,
        color           TEXT,
        tipo            TEXT CHECK (tipo IN ('ingreso', 'gasto')),
        inborrable      INTEGER NOT NULL CHECK (inborrable IN (0, 1)) DEFAULT 0,
        FOREIGN KEY (usuario_id) REFERENCES usuario(id)
    )
""")

db_connection.execute("""
    CREATE TABLE IF NOT EXISTS movimiento(
        id              INTEGER PRIMARY KEY,
        usuario_id      INTEGER NOT NULL,
        categoria_id    INTEGER NOT NULL,
        tipo_movimiento TEXT NOT NULL CHECK (tipo_movimiento IN ('ingreso','gasto')),
        valor           INTEGER NOT NULL CHECK (valor > 0),
        fecha           TEXT NOT NULL DEFAULT CURRENT_DATE,
        nombre          TEXT NOT NULL,
        detalle         TEXT,
        FOREIGN KEY (usuario_id) REFERENCES usuario(id),
        FOREIGN KEY (categoria_id) REFERENCES categoria(id)
    )
""")

db_connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_mov_usuario_fecha
    ON movimiento(usuario_id, fecha)
""")

db_connection.commit()
db_connection.close()