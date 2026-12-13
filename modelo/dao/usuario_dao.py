from modelo.conexion.conexionbd import ConexionBD

class UsuarioDAO:
    def __init__(self):
        self.bd = ConexionBD()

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