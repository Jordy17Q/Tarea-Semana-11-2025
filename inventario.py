from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = {}  # Diccionario: ID → Producto

    def agregar_producto(self, producto):
        if producto.id in self.productos:
            print("❌ El producto ya existe.")
        else:
            self.productos[producto.id] = producto
            print("✅ Producto agregado.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            print("🗑️ Producto eliminado.")
        else:
            print("❌ Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        producto = self.productos.get(id_producto)
        if producto:
            if cantidad is not None:
                producto.actualizar_cantidad(cantidad)
            if precio is not None:
                producto.actualizar_precio(precio)
            print("🔄 Producto actualizado.")
        else:
            print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        resultados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        return resultados

    def mostrar_todos(self):
        return list(self.productos.values())