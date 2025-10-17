from ConexionBD import conexxionBD

class RegistroBD:

    def __init__(self, host, port, user, password, database):
        self.conexion_obj = conexxionBD(host, port, user, password, database)

    def getRegistro(self):
        sql="""select id, Nombre AS Nombres, Apellidos, edad, estatura, Telefono, Genero feom regsitros order By Id Desc; """
        conexion = None
        cursor = None
        resultados = []
        try:
            conexion = self.conexion_obj.conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(sql)
            for fila in cursor:
                resultados.append(fila)
        finally:
            if cursor:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conexion:
                try:
                    conexion.close()
                except Exception:
                    pass
        return resultados

    def buscarUsuarios(self, filtro: str):
        sql = """select id, Nombre AS Nombres, Apellidos, edad, estatura, Telefono, Genero from registros where Nombre LIKE %s OR Apellidos LIKE %s OR Telefono LIKE %s ORDER BY Id DESC;"""
        valor_a_buscar = f"%{filtro}%"
        conexion = None
        cursor = None
        resultados = []
        try:
            conexion = self.conexion_obj.conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(sql, (valor_a_buscar, valor_a_buscar, valor_a_buscar))
            for fila in cursor:
                resultados.append(fila)
        finally:
            if cursor:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conexion:
                try:
                    conexion.close()
                except Exception:
                    pass
        return resultados