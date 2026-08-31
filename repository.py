async def obtener_autores(conn) -> list[dict]:
    rows = await conn.fetch("SELECT * FROM autores ORDER BY id")
    return [dict(row) for row in rows]


async def obtener_autor(conn, autor_id: int) -> dict | None:
    row = await conn.fetchrow("SELECT * FROM autores WHERE id = $1", autor_id)
    return dict(row) if row else None


async def crear_autor(conn, nombre: str, pais: str | None, birthday: int | None) -> dict:
    row = await conn.fetchrow(
        "INSERT INTO autores (nombre, pais, birthday) VALUES ($1, $2, $3) RETURNING *",
        nombre, pais, birthday,
    )
    return dict(row)


async def actualizar_autor(conn, autor_id, nombre, pais, birthday) -> dict | None:
    row = await conn.fetchrow(
        "UPDATE autores SET nombre = $1, pais = $2, birthday = $3 WHERE id = $4 RETURNING *",
        nombre, pais, birthday, autor_id,
    )
    return dict(row) if row else None


async def eliminar_autor(conn, autor_id: int) -> bool:
    result = await conn.execute("DELETE FROM autores WHERE id = $1", autor_id)
    return result == "DELETE 1"

async def obtener_libros_autor(conn, autor_id: int) -> list[dict]:
    rows = await conn.fetch(
        """
        SELECT libros.titulo, libros.anio_publicacion FROM relacion
            JOIN libros ON relacion.libros_id = libros.id 
        WHERE relacion.autor1_id = $1
        """,
        autor_id,
    )
    return [dict(row) for row in rows]