import sqlite3


def crear_y_cargar_datos(nombre, score):
    with sqlite3.connect(r'C:\Users\Doctor PC\Desktop\SEGUNDO PARCIAL LABO 1\src\puntaje.db') as conexion:
        try:
            cursor = conexion.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Jugadores';")
            tabla_existe = cursor.fetchone() is not None

            # Crear la tabla solo si no existe
            if not tabla_existe:
                sentencia_creacion = '''
                    CREATE TABLE Jugadores
                    (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT,
                        score INTEGER
                    )
                '''
                conexion.execute(sentencia_creacion)
                print('Tabla creada con Exito!')

            sentencia_insercion = '''
                INSERT INTO Jugadores
                (
                    nombre, score
                ) VALUES (?,?)
            '''

            consulta_top5 = '''
                SELECT nombre, score FROM Jugadores ORDER BY score DESC LIMIT 5
            '''
            cursor = conexion.execute(consulta_top5) # Ejecutar una consulta
            mejores_puntuaciones = cursor.fetchall()# Obtener todos los resultados de la consulta
            print('Top 5 mejores puntuaciones:', mejores_puntuaciones)
            
            conexion.execute(sentencia_insercion, (nombre, score))
            print('created')
            
            
       

        except Exception as e:
            print('ha ocurrido un error', e)



def consultar_datos() -> list:

  

    # Conectar a la base de datos
    with sqlite3.connect('src\puntaje.db') as conexion:
        # Crear un cursor
        cursor = conexion.cursor()

        # Ejecutar una consulta SELECT para obtener solo nombre y score
        cursor.execute("SELECT nombre, score FROM Jugadores ORDER BY score DESC LIMIT 5;")

        top_5_score = cursor.fetchall()

    return top_5_score


