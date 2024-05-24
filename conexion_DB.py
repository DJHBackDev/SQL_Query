import pyodbc 
from typing import Optional
import subprocess
import importlib.util


def prueba_libreria():
    """
    Verifica si la biblioteca pyodbc está instalada.
    Si no está instalada, la instala automáticamente.
    """
    spec = importlib.util.find_spec("pyodbc")
    if spec is None:
        print("La biblioteca pyodbc no está instalada. Instalando...")
        subprocess.check_call(["pip", "install", "pyodbc"])
    else:
        print("La biblioteca pyodbc ya está instalada.")


class Connection ():
    """
    Objeto para las conexiones a base de datos en sql.

        Servidor (str): El nombre del servidor de la base de datos.
        Database (str): El nombre de la base de datos a la que se quiere conectar.
        User (str): El nombre de usuario para la autenticación.
        PWD (str): La contraseña para la autenticación.
        Driver (str): El driver de la base de datos.


    Example:

    conn = conexion_DB.conn("localhost","Pruebas","sa","1234")

    """
    def __init__(self, server, database, username, password):
        self.server = server
        self.database = database
        self.username = username
        self.password = password
        self.driver = "SQL DRIVER"


def test_Conexion(conn : object):


    """
    Prueba la conexión a una base de datos SQL Server.

    Args:
        Servidor (str): El nombre del servidor de la base de datos.
        Database (str): El nombre de la base de datos a la que se quiere conectar.
        User (str): El nombre de usuario para la autenticación.
        PWD (str): La contraseña para la autenticación.

    Returns:
        None

    Raises:
        Exception: Si no se puede conectar a la base de datos.

    Example:
        >>> test_Conexion('127.0.0.1', 'Pruebas', 'user', '1234')
        conexion exitosa
    """
    prueba_libreria()
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )
        print("conexión exitosa")
    except Exception as e:
        print("Error connecting to SQL Server on localhost:", e)
    finally:
        if "conn" in locals() and conn:
            conn.close()



def Mostrar_informacion(conn:object, Table: str):
    """
    Muestra toda la información de la tabla seleccionada en una base de datos SQL Server.

    Args:
        Servidor (str): El nombre del servidor de la base de datos.
        Database (str): El nombre de la base de datos a la que se quiere conectar.
        User (str): El nombre de usuario para la autenticación.
        PWD (str): La contraseña para la autenticación.
        Table (str): El nombre de la tabla de la cual se quiere mostrar la información.

    Returns:
        None: La función no devuelve ningún valor, pero imprime la información de la tabla en un formato legible.

    Raises:
        pyodbc.Error: Si ocurre un error en la conexión o durante la ejecución de la consulta SQL.

    Example:
        >>> Mostrar_informacion('127.0.0.1', 'Pruebas', 'sa', '1234', 'MiTabla')
        nombre | direccion
        Juan | Calle 123
        Maria | Avenida 456
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {Table};")
        
        columns = [column[0] for column in cursor.description]
        print(" | ".join(columns))
        print("-" * (len(columns) * 15))

        rows = cursor.fetchall()
        for row in rows:
            print(" | ".join(str(value) for value in row))

    except pyodbc.Error as e:
        print(f"Error connecting to SQL Server or fetching data: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()



def Mostrar_informacion_Condicional(conn: object, Table: str, condition_column: str, condition_value: str):
    """
    Muestra la información de la tabla seleccionada en una base de datos SQL Server, filtrada por una condición WHERE.

    Args:
        Servidor (str): El nombre del servidor de la base de datos.
        Database (str): El nombre de la base de datos a la que se quiere conectar.
        User (str): El nombre de usuario para la autenticación.
        PWD (str): La contraseña para la autenticación.
        Table (str): El nombre de la tabla de la cual se quiere mostrar la información.
        condition_column (str): El nombre de la columna en la que se aplicará la condición WHERE.
        condition_value (str): El valor de la condición WHERE.

    Returns:
        None: La función no devuelve ningún valor, pero imprime la información de la tabla en un formato legible.

    Raises:
        pyodbc.Error: Si ocurre un error en la conexión o durante la ejecución de la consulta SQL.

    Example:
        >>> Mostrar_informacion_con_where('127.0.0.1', 'Pruebas', 'sa', '1234', 'MiTabla', 'edad', '30')
        nombre | direccion | edad
        -------------------------
        Juan | Calle 123 | 30
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {Table} WHERE {condition_column} = ?;", (condition_value,))
        
        # Obtener los nombres de las columnas
        columns = [column[0] for column in cursor.description]
        print(" | ".join(columns))
        print("-" * (len(columns) * 15))

        rows = cursor.fetchall()
        for row in rows:
            print(" | ".join(str(value) for value in row))

    except pyodbc.Error as e:
        print(f"Error connecting to SQL Server or fetching data: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()



def Eliminar_registros( conn: object, Table: str, condition_column: str, condition_value: str):
    """
    Elimina registros de una tabla seleccionada en una base de datos SQL Server.

    Args:
        Servidor (str): El nombre del servidor de la base de datos.
        Database (str): El nombre de la base de datos a la que se quiere conectar.
        User (str): El nombre de usuario para la autenticación.
        PWD (str): La contraseña para la autenticación.
        Table (str): El nombre de la tabla de la cual se eliminarán los registros.
        condition_column (str): El nombre de la columna en la que se aplicará la condición WHERE.
        condition_value (str): El valor de la condición WHERE.

    Returns:
        None: La función no devuelve ningún valor, pero elimina los registros de la tabla especificada.

    Raises:
        pyodbc.Error: Si ocurre un error en la conexión o durante la ejecución de la consulta SQL.
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {Table} WHERE {condition_column} = ?;", (condition_value,))
        conn.commit()
        print("Eliminación exitosa.")

    except pyodbc.Error as e:
        print(f"Error connecting to SQL Server or deleting data: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()


def Actualizar_informacion( conn: object, *Table: str, set_column: str, set_value: str, condition_column: str, condition_value: str):
    """
    Actualiza la información en una tabla seleccionada en una base de datos SQL Server.

    Args:
        conn (object): Conexión a la base de datos.
        table (str): El nombre de la tabla en la que se realizará la actualización.
        set_column (str): El nombre de la columna que se actualizará.
        set_value (str): El nuevo valor que se asignará a la columna.
        condition_column (str): El nombre de la columna en la que se aplicará la condición WHERE.
        condition_value (str): El valor de la condición WHERE.

    Returns:
        None: La función no devuelve ningún valor, pero actualiza la información en la tabla especificada.

    Raises:
        pyodbc.Error: Si ocurre un error en la conexión o durante la ejecución de la consulta SQL.
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )
        cursor = conn.cursor()
        cursor.execute(f"UPDATE {Table} SET {set_column} = ? WHERE {condition_column} = ?;", (set_value, condition_value))
        conn.commit()
        print("Actualización exitosa.")

    except pyodbc.Error as e:
        print(f"Error connecting to SQL Server or updating data: {e}")
    finally:
        if 'conn' in locals() and conn:
            conn.close()


def mostrar_tablas(conn:object)-> list[str]:
    """
    
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )  

        lista_tablas = []

        cursor = conn.cursor()
        cursor.execute("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES")
        tablas = cursor.fetchall()

        print("Nombre de las tablas:")
        for tabla in tablas:
            lista_tablas.append(tabla[0])
        
        return lista_tablas

    except Exception as e:
        print(f"Error: {e}")

    finally:
        conn.close()



def crear_tabla(conn, nombre_tabla, columnas):
    """
    Crea una tabla en una base de datos de SQL Server.

    Parámetros:
    - conn: Objeto de conexión a la base de datos utilizando PyODBC.
    - nombre_tabla: Nombre de la tabla que se va a crear.
    - columnas: Lista de tuplas donde cada tupla representa una columna de la tabla.
                El primer elemento de la tupla es el nombre de la columna y el segundo
                elemento es el tipo de datos de la columna en formato SQL Server.
                Ejemplo: [('id', 'int'), ('nombre', 'nvarchar(50)'), ('edad', 'int')]
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{SQL Server}};SERVER={conn.server};DATABASE={conn.database};UID={conn.username};PWD={conn.password}"
        )  

        cursor = conn.cursor()
        
        # Construir la sentencia SQL para crear la tabla
        sql = f"CREATE TABLE {nombre_tabla} ("
        for columna in columnas:
            nombre_columna, tipo_dato = columna
            sql += f"{nombre_columna} {tipo_dato}, "
        sql = sql.rstrip(", ") + ")"  # Eliminar la última coma y agregar paréntesis de cierre
        
        # Ejecutar la sentencia SQL
        cursor.execute(sql)
        conn.commit()
        print(f"Tabla '{nombre_tabla}' creada con éxito.")
    except Exception as e:
        print(f"No se pudo crear la tabla '{nombre_tabla}': {str(e)}")
    finally:
        conn.close()