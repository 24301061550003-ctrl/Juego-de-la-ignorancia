 # Importa la librería para conectarse a la bases de datos MySQL
import pymysql

# Esta función recupera todas las categorías desde la base de datos
def recupera_categoria():
    # Conexión a la base de datos 'ignorancia' usando el usuario 'root' sin contraseña
    conn = pymysql.connect(host='localhost', user='root', passwd="", db='juego_de_la_ignorancia')
    
    # Crea un cursor para ejecutar comandos SQL
    cursor = conn.cursor()
    
    # Ejecuta una consulta para obtener solo la descripción de cada categoría
    cursor.execute('select descripcion from categoria')
    
    # Guarda todos los resultados en la variable 'categorias'
    categorias = cursor.fetchall()
    
    # Cierra la conexión
    conn.close()
    
    # Devuelve la lista de categorías
    return categorias

# Esta función recupera todas las preguntas relacionadas con una categoría específica
def recupera_preguntas(cat):
    # Conexión a la base de datos
    conn = pymysql.connect(host='localhost', user='root', passwd='', db='juego_de_la_ignorancia')
    cursor = conn.cursor()
    
    # Crea una consulta SQL para obtener las preguntas y respuestas de esa categoría
    consulta = 'select b.id_pregunta, b.pregunta, b.opcion_1, b.opcion_2, b.opcion_3, b.opcion_4, b.correcto, b.id_pregunta '
    consulta += 'from categoria a, pregunta b '
    consulta += 'where a.descripcion="' + cat + '" and b.id_categoria=a.id_categoria'
    
    # Ejecuta la consulta
    cursor.execute(consulta)
    
    # Guarda los resultados (preguntas) en una variable
    preguntas = cursor.fetchall()
    
    # Cierra la conexión correctamente
    conn.close()
    
    # Devueve las preguntas encontradas
    return preguntas

#AQUI EMPIEZA LA MODIFICACION 
def recupera_usuarios():
    # Conexión a la base de datos
    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_de_la_ignorancia'
    )

    cursor = conn.cursor()

    # Recupera solo los nombres de la tabla usuario
    cursor.execute("SELECT nombre FROM usuario")

    usuarios = cursor.fetchall()

    # Cierra conexión
    conn.close()

    return usuarios


def actualizar_puntos(id_usuario, id_categoria, puntos):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_de_la_ignorancia'
    )
    cursor = conn.cursor()

    # Llama al procedimiento almacenado
    cursor.execute(
        "CALL sp_actualiza_usuario_categoria(%s, %s, %s)",
        (id_usuario, id_categoria, puntos)
    )

    conn.commit()
    conn.close()


def obtener_puntos(id_usuario):
    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_de_la_ignorancia'
    )
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(puntos)
        FROM usuario_categoria
        WHERE id_usuario = %s
    """, (id_usuario,))

    resultado = cursor.fetchone()[0]

    conn.close()

    return resultado if resultado else 0


def obtener_id_usuario(nombre):

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_de_la_ignorancia'
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT id_usuario FROM usuario WHERE nombre = %s",
        (nombre,)
    )

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        return resultado[0]
    else:
        return None
    
def insertar_usuario(nombre):

    conn = pymysql.connect(
        host='localhost',
        user='root',
        passwd='',
        db='juego_de_la_ignorancia'
    )

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO usuario(nombre) VALUES(%s)",
        (nombre,)
    )

    conn.commit()

    conn.close()

#AQUI TERMINA LA MODIFICACION 