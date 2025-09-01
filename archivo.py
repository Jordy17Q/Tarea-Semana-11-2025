import json
from producto import Producto

def guardar_inventario(inventario, ruta):
    datos = {
        id: {
            "nombre": p.nombre,
            "cantidad": p.cantidad,
            "precio": p.precio
        } for id, p in inventario.productos.items()
    }
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4)
    print("📁 Inventario guardado.")

def cargar_inventario(ruta):
    from inventario import Inventario
    inventario = Inventario()
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
            for id, info in datos.items():
                producto = Producto(id, info["nombre"], info["cantidad"], info["precio"])
                inventario.agregar_producto(producto)
        print("📂 Inventario cargado.")
    except FileNotFoundError:
        print("⚠️ Archivo no encontrado. Se creará uno nuevo.")
    return inventario