from modelo.dao.producto_dao import ProductoDAO

dao = ProductoDAO()

print("--- 1. CONSULTAR PRODUCTOS ---")
for p in dao.consultar():
    print(p)

print("\n--- 2. INSERTAR PRU001 ---")
print("Aviso:", dao.insertar("PRU001", "Producto de Prueba", "PZA", 150.50, 10))

print("\n--- 3. BUSCAR PRU001 ---")
print(dao.buscar("PRU001"))

print("\n--- 4. MODIFICAR PRU001 ---")
print("Aviso:", dao.modificar("PRU001", "Producto Editado", "CAJA", 299.99, 25))
print("Actualizado:", dao.buscar("PRU001"))

print("\n--- 5. ELIMINAR PRU001 ---")
print("Aviso:", dao.eliminar("PRU001"))