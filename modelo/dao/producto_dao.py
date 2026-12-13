from modelo.conexion.conexionbd import ConexionBD

class ProductoDAO:
    def __init__(self):
        self.bd = ConexionBD()

    def _limpiar_precio(self, valor):
        if valor is None:
            return 0.0
        if isinstance(valor, (int, float)):
            return float(valor)
        texto = str(valor).replace('$', '').replace(',', '').strip()
        try:
            return float(texto)
        except ValueError:
            return 0.0

    def _formatear_producto(self, fila):
        if not fila:
            return None
        return {
            'clave': fila['clave'].strip() if fila.get('clave') else '',
            'descripcion': fila.get('descripcion', '').strip(),
            'unidad': fila['unidad'].strip() if fila.get('unidad') else '',
            'precio': self._limpiar_precio(fila.get('precio')),
            'existencia': int(fila.get('existencia', 0))
        }

    def consultar(self):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM inventarios.fn_obtener_todos_productos();")
                filas = cur.fetchall()
                return [self._formatear_producto(f) for f in filas]
        finally:
            self.bd.desconectar()

    def buscar(self, clave):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM inventarios.fn_obtener_producto_por_clave(%s::bpchar);", (clave,))
                fila = cur.fetchone()
                return self._formatear_producto(fila)
        finally:
            self.bd.desconectar()

    def insertar(self, clave, descripcion, unidad, precio, existencia):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_insertar_producto(%s::bpchar, %s::varchar, %s::bpchar, %s::numeric, %s::integer);",
                    (clave, descripcion, unidad, float(precio), int(existencia))
                )
            conn.commit()
            return self.bd.avisos[-1] if self.bd.avisos else "Producto guardado."
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            self.bd.desconectar()

    def modificar(self, clave, descripcion, unidad, precio, existencia):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_modificar_producto(%s::bpchar, %s::varchar, %s::bpchar, %s::numeric, %s::integer);",
                    (clave, descripcion, unidad, float(precio), int(existencia))
                )
            conn.commit()
            return self.bd.avisos[-1] if self.bd.avisos else "Producto actualizado."
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            self.bd.desconectar()

    def eliminar(self, clave):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("CALL inventarios.sp_eliminar_producto(%s::bpchar);", (clave,))
            conn.commit()
            return self.bd.avisos[-1] if self.bd.avisos else "Producto eliminado."
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            self.bd.desconectar()