import sqlite3

def borrar_categoria(conexion: sqlite3.Connection, usuario_id, categoria_id): 
    otros_id = conexion.execute(
        """
        SELECT id FROM categoria
        WHERE usuario_id = ? AND inborrable = 1
        """,
        (usuario_id,)
    ).fetchone()
    
    try:
        conexion.execute(
            """
            UPDATE movimiento
            SET categoria_id = ?
            WHERE usuario_id = ? AND categoria_id = ?
            """,
            (otros_id[0], usuario_id, categoria_id)
        )
        
        registros = conexion.execute(
            """
            DELETE FROM categoria
            WHERE id = ? AND usuario_id = ? AND inborrable = 0
            """,
            (categoria_id, usuario_id)
        ).rowcount
        if not registros:
            conexion.rollback()
            return False
        
        conexion.commit()
        return True
    
    except sqlite3.Error:
        conexion.rollback()
        return False