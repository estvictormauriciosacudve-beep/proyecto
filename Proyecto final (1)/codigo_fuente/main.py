import json
import tkinter as tk
from tkinter import messagebox
# IMPORTACIÓN DE PILLOW PARA MANEJAR TU IMAGEN QR.JPEG
from PIL import Image, ImageTk

# ==========================================
# 1. MÓDULO DE LÓGICA (Conceptos POO)
# ==========================================
class Producto:
    def __init__(self, id_prod, nombre, precio, categoria, stock):
        self.__id = id_prod  # ENCAPSULAMIENTO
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


# ==========================================
# 2. MÓDULO DE INTERFAZ GRÁFICA (Tkinter)
# ==========================================
class AplicacionTienda:
    def __init__(self, root):
        self.root = root
        self.root.title("Hipermercado Virtual - Hipermaxi")
        self.root.geometry("720x670")
        
        self.sistema = SistemaTienda()
        self.carrito = Carrito()
        
        self.ventana_login()

    def ventana_login(self):
        self.limpiar_pantalla()
        
        tk.Label(self.root, text="HIPERMERCADO VIRTUAL HIPERMAXI", font=("Arial", 18, "bold"), fg="red").pack(pady=40)
        tk.Label(self.root, text="Nombre del Cliente (Inicio de Sesión):", font=("Arial", 12)).pack(pady=5)
        
        self.entry_usuario = tk.Entry(self.root, font=("Arial", 12), width=25)
        self.entry_usuario.pack(pady=5)
        
        tk.Button(self.root, text="Ingresar a la Tienda", font=("Arial", 11, "bold"), bg="green", fg="white", padx=15, command=self.ingresar_tienda).pack(pady=30)

    def ingresar_tienda(self):
        usuario = self.entry_usuario.get().strip()
        if not usuario:
            messagebox.showerror("Error de Validación", "Debe ingresar su nombre para continuar.")
            return
        self.usuario_actual = usuario
        self.ventana_catalogo()

    def ventana_catalogo(self):
        self.limpiar_pantalla()
        
        frame_superior = tk.Frame(self.root)
        frame_superior.pack(fill="x", padx=15, pady=5)
        
        tk.Label(frame_superior, text=f"Cliente Activo: {self.usuario_actual}", font=("Arial", 11, "italic"), fg="blue").pack(side="left")
        tk.Button(frame_superior, text="← Cerrar Sesión", font=("Arial", 9, "bold"), bg="gray", fg="white", command=self.ventana_login).pack(side="right")
        
        tk.Label(self.root, text="Catálogo Completo de Productos", font=("Arial", 14, "bold")).pack(pady=5)
        
        frame_contenedor = tk.Frame(self.root)
        frame_contenedor.pack(fill="both", expand=True, padx=15, pady=5)

        canvas = tk.Canvas(frame_contenedor)
        scrollbar = tk.Scrollbar(frame_contenedor, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        for p in self.sistema.productos:
            frame_p = tk.Frame(scrollable_frame, bd=1, relief="groove")
            frame_p.pack(fill="x", pady=4, ipady=4, padx=5)
            
            lbl_texto = f" {p.nombre}\n [{p.categoria}]  •  Precio: Bs. {p.precio:.2f}  •  Disponibles: {p.stock} unid."
            tk.Label(frame_p, text=lbl_texto, font=("Arial", 10), width=52, anchor="w", justify="left").pack(side="left", padx=5)
            
            btn_add = tk.Button(frame_p, text="Añadir", bg="lightblue", font=("Arial", 9, "bold"), width=8, command=lambda prod=p: self.añadir_al_carrito(prod))
            btn_add.pack(side="right", padx=15)

        btn_pagar_frame = tk.Frame(self.root)
        btn_pagar_frame.pack(side="bottom", fill="x", pady=15)
        tk.Button(btn_pagar_frame, text="Ver Carrito y Procesar Pago →", bg="orange", font=("Arial", 12, "bold"), command=self.ventana_pago).pack()

    def añadir_al_carrito(self, producto):
        if self.carrito.agregar(producto, 1):
            producto.stock -= 1
            self.sistema.guardar_inventario()
            messagebox.showinfo("Carrito", f"Añadido al carrito:\n{producto.nombre}\n(Puedes volver a presionar para llevar más)")
            self.ventana_catalogo()
        else:
            messagebox.showerror("Sin Stock", f"Lo sentimos, ya no queda stock de: {producto.nombre}")

    def ventana_pago(self):
        if not self.carrito.items:
            messagebox.showwarning("Carrito Vacío", "No has añadido ningún producto al carrito todavía.")
            return

        self.limpiar_pantalla()
        
        frame_nav = tk.Frame(self.root)
        frame_nav.pack(fill="x", padx=15, pady=5)
        tk.Button(frame_nav, text="← Volver al Catálogo", font=("Arial", 9, "bold"), bg="gray", fg="white", command=self.ventana_catalogo).pack(side="left")
        
        tk.Label(self.root, text="Resumen de Compra y Facturación", font=("Arial", 14, "bold")).pack(pady=5)
        
        frame_detalle = tk.LabelFrame(self.root, text=" Artículos en el Carrito ", font=("Arial", 10, "bold"))
        frame_detalle.pack(fill="both", expand=True, padx=20, pady=5)
        
        txt_carrito = tk.Text(frame_detalle, font=("Courier", 10), height=6, bg="#f9f9f9")
        txt_carrito.pack(fill="both", expand=True, padx=5, pady=5)
        
        txt_carrito.insert(tk.END, f"{'PRODUCTO':<35} {'CANT.':<7} {'SUBTOTAL':<10}\n")
        txt_carrito.insert(tk.END, "-" * 55 + "\n")
        for item in self.carrito.items.values():
            p = item["producto"]
            cant = item["cantidad"]
            subt = p.precio * cant
            nombre_corto = p.nombre[:32]
            txt_carrito.insert(tk.END, f"{nombre_corto:<35} {f'x{cant}':<7} {f'Bs. {subt:.2f}':<10}\n")
        txt_carrito.config(state="disabled")
        
        total = self.carrito.calcular_total()
        tk.Label(self.root, text=f"MONTO TOTAL A PAGAR: Bs. {total:.2f}", font=("Arial", 13, "bold"), fg="red").pack(pady=5)
        
        tk.Label(self.root, text="Seleccione su opción de pago:", font=("Arial", 11, "bold")).pack(pady=5)
        
        self.metodo_pago = tk.StringVar(value="QR")
        frame_radios = tk.Frame(self.root)
        frame_radios.pack()
        
        tk.Radiobutton(frame_radios, text="Código QR Simple", variable=self.metodo_pago, value="QR", font=("Arial", 10), command=self.actualizar_formulario_pago).pack(side="left", padx=20)
        tk.Radiobutton(frame_radios, text="Tarjeta de Débito/Crédito", variable=self.metodo_pago, value="TARJETA", font=("Arial", 10), command=self.actualizar_formulario_pago).pack(side="left", padx=20)
        
        self.frame_dinamico = tk.Frame(self.root, bd=1, relief="sunken", pady=10, padx=10, bg="#f0f0f0")
        self.frame_dinamico.pack(fill="x", padx=40, pady=10)
        
        self.actualizar_formulario_pago()

        tk.Button(self.root, text="Validar y Finalizar Pedido ✔", bg="green", fg="white", font=("Arial", 12, "bold"), command=self.procesar_pago).pack(side="bottom", pady=15)

    def actualizar_formulario_pago(self):
        for widget in self.frame_dinamico.winfo_children():
            widget.destroy()
            
        opcion = self.metodo_pago.get()
        
        if opcion == "QR":
            self.frame_dinamico.config(bg="#f0f0f0")
            
            # --- AQUÍ EMPIEZA TU IMAGEN REAL QR.JPEG CON PILLOW ---
            try:
                # Abre tu archivo real QR.jpeg
                img_original = Image.open("QR.jpeg")
                # Redimensión vertical inteligente para que quepa bien el comprobante de Yape
                img_redimensionada = img_original.resize((120, 140), Image.Resampling.LANCZOS)
                self.img_qr = ImageTk.PhotoImage(img_redimensionada)
                
                lbl_qr_img = tk.Label(self.frame_dinamico, image=self.img_qr, bg="white")
                lbl_qr_img.pack(side="left", padx=15)
            except Exception:
                # Respaldo automático por si el archivo no está en la misma carpeta
                frame_qr_respaldo = tk.Frame(self.frame_dinamico, width=120, height=140, bg="black")
                frame_qr_respaldo.pack(side="left", padx=15)
                tk.Label(frame_qr_respaldo, text="[ QR ]\nYAPE", bg="white", font=("Arial", 11, "bold"), width=10, height=5).pack(padx=5, pady=5)
            
            frame_inputs = tk.Frame(self.frame_dinamico, bg="#f0f0f0")
            frame_inputs.pack(side="right", fill="both", expand=True)
            
            tk.Label(frame_inputs, text="Escanee el código QR desde su app Yape / Banco.\nIngrese Nro. de Comprobante / Transacción:", font=("Arial", 9, "bold"), bg="#f0f0f0", justify="left").pack(pady=5, anchor="w")
            self.entry_comprobante = tk.Entry(frame_inputs, font=("Arial", 11), width=22)
            self.entry_comprobante.pack(pady=5, anchor="w")
            
        elif opcion == "TARJETA":
            self.frame_dinamico.config(bg="#e8e8e8")
            tk.Label(self.frame_dinamico, text="Pasarela de Pago Segura con Tarjeta", font=("Arial", 10, "bold"), bg="#e8e8e8", fg="blue").grid(row=0, column=0, columnspan=2, pady=5)
            
            tk.Label(self.frame_dinamico, text="Número de Tarjeta:", bg="#e8e8e8").grid(row=1, column=0, sticky="e", pady=2)
            self.entry_tarjeta = tk.Entry(self.frame_dinamico, font=("Arial", 10), width=20)
            self.entry_tarjeta.grid(row=1, column=1, sticky="w", pady=2, padx=5)
            
            tk.Label(self.frame_dinamico, text="Código de Seguridad (CVV):", bg="#e8e8e8").grid(row=2, column=0, sticky="e", pady=2)
            self.entry_cvv = tk.Entry(self.frame_dinamico, font=("Arial", 10), width=6, show="*")
            self.entry_cvv.grid(row=2, column=1, sticky="w", pady=2, padx=5)

    def procesar_pago(self):
        opcion = self.metodo_pago.get()
        
        if opcion == "QR":
            comp = self.entry_comprobante.get().strip()
            if not comp:
                messagebox.showerror("Error de Validación", "Debe registrar el número de comprobante para validar la transferencia por QR.")
                return
            mensaje_exito = f"¡Pago QR verificado correctamente!\nComprobante Yape: {comp}"
        else:
            nro = self.entry_tarjeta.get().strip()
            cvv = self.entry_cvv.get().strip()
            if not nro or not cvv:
                messagebox.showerror("Error de Validación", "Debe ingresar los datos completos de su tarjeta bancaria.")
                return
            mensaje_exito = "¡Transacción con tarjeta aprobada por la pasarela bancaria!"
        
        messagebox.showinfo("Transacción Exitosa", f"{mensaje_exito}\n\nSu pedido de Hipermaxi ha sido procesado y va en camino.")
        self.carrito.vaciar()
        self.ventana_login()

    def limpiar_pantalla(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionTienda(root)
    root.mainloop()