from modelo.conexion.conexionbd import ConexionBD

class UsuarioDAO:
    def __init__(self):
        self.bd = ConexionBD()

    def _formatear_usuario(self, fila):
        if not fila:
            return None
        return {
            'nickname': fila['nickname'].strip() if fila.get('nickname') else '',
            'password': fila['password'].strip() if fila.get('password') else '',
            'nombre': fila['nombre'].strip() if fila.get('nombre') else ''
        }

    def validar(self, nickname, password):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT * FROM mantenimiento.fn_obtener_usuario_por_nickname(%s::varchar);",
                    (nickname.strip(),)
                )
                usuario = cur.fetchone()
                if usuario and usuario.get('password', '').strip() == password.strip():
                    return {
                        'nickname': usuario['nickname'].strip(),
                        'nombre': usuario.get('nombre', '').strip()
                    }
                return None
        finally:
            self.bd.desconectar()

    def consultar(self):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM mantenimiento.fn_obtener_todos_usuarios();")
                filas = cur.fetchall()
                return [self._formatear_usuario(f) for f in filas]
        finally:
            self.bd.desconectar()

    def buscar(self, nickname):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT * FROM mantenimiento.fn_obtener_usuario_por_nickname(%s::varchar);",
                    (nickname.strip(),)
                )
                fila = cur.fetchone()
                return self._formatear_usuario(fila)
        finally:
            self.bd.desconectar()

    def insertar(self, nickname, password, nombre):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL mantenimiento.sp_insertar_usuario(%s::varchar, %s::varchar, %s::varchar);",
                    (nickname.strip(), password.strip(), nombre.strip())
                )
            conn.commit()
            return self.bd.avisos[-1] if self.bd.avisos else "Usuario guardado correctamente."
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            self.bd.desconectar()

    def modificar(self, nickname, password, nombre):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL mantenimiento.sp_modificar_usuario(%s::varchar, %s::varchar, %s::varchar);",
                    (nickname.strip(), password.strip(), nombre.strip())
                )
            conn.commit()
            return self.bd.avisos[-1] if self.bd.avisos else "Usuario actualizado correctamente."
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            self.bd.desconectar()

    def eliminar(self, nickname):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL mantenimiento.sp_eliminar_usuario(%s::varchar);",
                    (nickname.strip(),)
                )
            conn.commit()
            return self.bd.avisos[-1] if self.bd.avisos else "Usuario eliminado correctamente."
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            self.bd.desconectar()