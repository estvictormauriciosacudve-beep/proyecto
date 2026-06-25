import json

class Producto:
    def __init__(self, id_prod, nombre, precio, categoria, stock):
        self.__id = id_prod  # ENCAPSULAMIENTO (Atributo Privado)
        self.nombre = nombre
        self.precio = float(precio)
        self.categoria = categoria
        self.stock = int(stock)

    def obtener_id(self):
        return self.__id

class Carrito:
    def __init__(self):
        self.items = {}  # COMPOSICIÓN

    def agregar(self, producto, cantidad=1):
        p_id = producto.obtener_id()
        if producto.stock >= cantidad:
            if p_id in self.items:
                self.items[p_id]["cantidad"] += cantidad
            else:
                self.items[p_id] = {"producto": producto, "cantidad": cantidad}
            return True
        return False

    def calcular_total(self):
        return sum(item["producto"].precio * item["cantidad"] for item in self.items.values())

    def vaciar(self):
        self.items = {}

class SistemaTienda:
    def __init__(self):
        self.productos = []
        self.cargar_inventario()

    def cargar_inventario(self):
        try:
            with open("inventario.json", "r") as f:
                datos = json.load(f)
                for p in datos:
                    self.productos.append(Producto(p["id"], p["nombre"], p["precio"], p["categoria"], p["stock"]))
        except FileNotFoundError:
            self.productos = [
                Producto(1, "Arroz Grano de Oro (1 Kg)", 8.50, "Abarrotes", 50),
                Producto(2, "Aceite Fino (1 Litro)", 13.00, "Abarrotes", 40),
                Producto(3, "Fideo Lanzo Espagueti (1 Kg)", 9.00, "Abarrotes", 60),
                Producto(4, "Azucar Guabira (1 Kg)", 6.50, "Abarrotes", 80),
                Producto(5, "Harina FAM (1 Kg)", 7.00, "Abarrotes", 45),
                Producto(6, "Carne de Res - Lomito (1 Kg)", 45.00, "Carnes", 15),
                Producto(7, "Pollo Entero Sofia (1 Kg)", 16.50, "Carnes", 30),
                Producto(8, "Chuleta de Cerdo (1 Kg)", 28.00, "Carnes", 20),
                Producto(10, "Leche Entera Pil (1 Litro)", 6.50, "Lácteos", 100),
                Producto(11, "Yogurt Frutilla Pil (1 Litro)", 12.50, "Lácteos", 25),
                Producto(14, "Pan Molde Bimbo Grande", 18.00, "Panadería", 20),
                Producto(16, "Galletas Agua Mabel", 7.50, "Panadería", 50),
                Producto(17, "Coca Cola Original (3 Litros)", 14.50, "Bebidas", 60),
                Producto(18, "Agua Vital sin Gas (2 Litros)", 6.00, "Bebidas", 70),
                Producto(25, "Detergente Omo Max (1 Kg)", 18.50, "Limpieza", 25),
                Producto(28, "Papel Higienico Scott (4 rollos)", 12.00, "Limpieza", 50),
                Producto(29, "Pasta de Dientes Colgate Max", 12.00, "Cuidado Personal", 40),
                Producto(31, "Jaboncillo Liquido Protex", 15.00, "Cuidado Personal", 35)
            ]
            self.guardar_inventario()

    def guardar_inventario(self):
        datos = []
        for p in self.productos:
            datos.append({
                "id": p.obtener_id(),
                "nombre": p.nombre,
                "precio": p.precio,
                "categoria": p.categoria,
                "stock": p.stock
            })
        with open("inventario.json", "w") as f:
            json.dump(datos, f, indent=4)