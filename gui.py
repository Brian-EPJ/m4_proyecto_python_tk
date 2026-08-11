import tkinter as tk
from tkinter import messagebox, ttk
from modelo import ClienteRegular, ClientePremium, ClienteCorporativo
from excepciones import ErrorValidacion, ClienteDuplicadoError
import persistencia

class AplicacionClientes:
    """
    Clase encargada de gestionar la Interfaz Gráfica de Usuario (GUI) y la 
    comunicación con la capa de modelos (lógica de negocio).
    """
    
    def __init__(self, root):
        """Inicializa la ventana principal y carga los datos existentes."""
        self.root = root
        self.root.title("Gestión de Clientes - Panel de Control")
        self.root.geometry("700x400")

        # Carga la lista de clientes desde el archivo de texto al iniciar
        self.clientes = persistencia.cargar_clientes()
        
        self.crear_interfaz_principal()
        self.actualizar_lista()

    def crear_interfaz_principal(self):
        """Construye y posiciona los elementos visuales de la ventana principal."""
        # Frame contenedor para los botones superiores
        frame_botones = tk.Frame(self.root, pady=10)
        frame_botones.pack(fill="x", padx=10)
        
        # Declaración de botones con sus respectivos comandos (callbacks)
        tk.Button(frame_botones, text="➕ Nuevo Cliente", command=lambda: self.abrir_formulario()).pack(side="left", padx=5)
        tk.Button(frame_botones, text="✏️ Editar Seleccionado", command=self.editar_cliente_seleccionado).pack(side="left", padx=5)
        tk.Button(frame_botones, text="🗑️ Eliminar", command=self.eliminar_cliente).pack(side="left", padx=5)
        tk.Button(frame_botones, text="⭐ Ver Beneficios", command=self.ver_beneficio).pack(side="right", padx=5)

        # Configuración de la tabla (Treeview) para mostrar los registros
        self.tree = ttk.Treeview(self.root, columns=("ID", "Nombre", "Tipo", "Email"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Tipo", text="Tipo")
        self.tree.heading("Email", text="Email")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def abrir_formulario(self, cliente_a_editar=None):
        """
        Abre una ventana modal (Toplevel) para ingresar o modificar datos.
        
        Args:
            cliente_a_editar (Cliente, opcional): Si se envía, la ventana se 
            comportará como formulario de edición cargando sus datos.
        """
        modal = tk.Toplevel(self.root)
        modal.title("Editar Cliente" if cliente_a_editar else "Nuevo Cliente")
        modal.geometry("350x300")
        modal.grab_set()  # Bloquea la interacción con la ventana principal

        # Variables de control de Tkinter para vincular con las entradas de texto
        var_id = tk.StringVar(value=cliente_a_editar.identificador if cliente_a_editar else "")
        var_nombre = tk.StringVar(value=cliente_a_editar.nombre if cliente_a_editar else "")
        var_email = tk.StringVar(value=cliente_a_editar.email if cliente_a_editar else "")
        var_telefono = tk.StringVar(value=cliente_a_editar.telefono if cliente_a_editar else "")
        var_direccion = tk.StringVar(value=cliente_a_editar.direccion if cliente_a_editar else "")
        
        # Determina el tipo actual si se está editando para preseleccionar el Combobox
        tipo_actual = "Regular"
        dato_extra_actual = ""
        if cliente_a_editar:
            tipo_actual = cliente_a_editar.__class__.__name__.replace("Cliente", "")
            if tipo_actual == "Premium": dato_extra_actual = cliente_a_editar.nivel_vip
            if tipo_actual == "Corporativo": dato_extra_actual = cliente_a_editar.rut_empresa
            
        var_tipo = tk.StringVar(value=tipo_actual)
        var_dato_extra = tk.StringVar(value=dato_extra_actual)

        # Generación iterativa de campos de texto básicos
        campos = [("ID:", var_id), ("Nombre:", var_nombre), ("Email:", var_email), 
                  ("Teléfono:", var_telefono), ("Dirección:", var_direccion)]
        
        for i, (label, var) in enumerate(campos):
            tk.Label(modal, text=label).grid(row=i, column=0, sticky="e", padx=10, pady=5)
            # El ID actúa como llave primaria, no debe ser modificable en la edición
            estado = "readonly" if cliente_a_editar and label == "ID:" else "normal"
            tk.Entry(modal, textvariable=var, state=estado).grid(row=i, column=1, pady=5)

        # Menú desplegable para seleccionar la subclase
        tk.Label(modal, text="Tipo:").grid(row=5, column=0, sticky="e", padx=10, pady=5)
        combo_tipo = ttk.Combobox(modal, textvariable=var_tipo, values=("Regular", "Premium", "Corporativo"), state="readonly")
        combo_tipo.grid(row=5, column=1, pady=5)

        # Campo extra dinámico (aparece/desaparece según el tipo de cliente)
        label_extra = tk.Label(modal, text="Dato Extra:")
        entry_extra = tk.Entry(modal, textvariable=var_dato_extra)

        def actualizar_campo_extra(*args):
            """Manejador de eventos que modifica la interfaz según el tipo seleccionado."""
            tipo = var_tipo.get()
            if tipo == "Premium":
                label_extra.config(text="Nivel VIP (Ej: Oro):")
                label_extra.grid(row=6, column=0, sticky="e", padx=10, pady=5)
                entry_extra.grid(row=6, column=1, pady=5)
            elif tipo == "Corporativo":
                label_extra.config(text="RUT de Empresa o Corporativo:")
                label_extra.grid(row=6, column=0, sticky="e", padx=10, pady=5)
                entry_extra.grid(row=6, column=1, pady=5)
            else:
                # Oculta los campos si es Cliente Regular
                label_extra.grid_forget()
                entry_extra.grid_forget()

        # Vincula el cambio de valor del Combobox a la función de actualización
        var_tipo.trace("w", actualizar_campo_extra)
        actualizar_campo_extra() 

        def guardar():
            """Recopila los datos, instancia los objetos y maneja las excepciones."""
            try:
                # Validación de unicidad
                if not cliente_a_editar:
                    if any(c.identificador == var_id.get() for c in self.clientes):
                        raise ClienteDuplicadoError("El ID ya existe en el sistema.")

                tipo = var_tipo.get()
                
                # Instanciación dinámica basada en la selección (Aplica Polimorfismo)
                if tipo == "Regular":
                    nuevo = ClienteRegular(var_id.get(), var_nombre.get(), var_email.get(), var_telefono.get(), var_direccion.get())
                elif tipo == "Premium":
                    nuevo = ClientePremium(var_id.get(), var_nombre.get(), var_email.get(), var_telefono.get(), var_direccion.get(), var_dato_extra.get())
                else:
                    nuevo = ClienteCorporativo(var_id.get(), var_nombre.get(), var_email.get(), var_telefono.get(), var_direccion.get(), var_dato_extra.get())

                # Reemplaza si es edición, añade si es creación
                if cliente_a_editar:
                    idx = next(i for i, c in enumerate(self.clientes) if c.identificador == var_id.get())
                    self.clientes[idx] = nuevo
                else:
                    self.clientes.append(nuevo)

                persistencia.guardar_clientes(self.clientes)
                self.actualizar_lista()
                modal.destroy()
                messagebox.showinfo("Éxito", "Operación guardada correctamente.")

            # Bloques Catch para capturar errores de las clases modelo
            except ErrorValidacion as e:
                messagebox.showerror("Error de Validación", str(e), parent=modal)
            except ValueError as e:
                messagebox.showerror("Error", str(e), parent=modal)
            except Exception as e:
                messagebox.showerror("Error Crítico", f"Error inesperado: {e}", parent=modal)

        tk.Button(modal, text="Guardar Cambios", command=guardar, bg="green", fg="white").grid(row=7, column=0, columnspan=2, pady=15)

    def editar_cliente_seleccionado(self):
        """Identifica el registro seleccionado en la tabla y abre el modal de edición."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Seleccione un cliente para editar.")
            return
        id_cliente = str(self.tree.item(seleccion)['values'][0])
        # Búsqueda del objeto en la lista usando una expresión generadora
        cliente = next((c for c in self.clientes if c.identificador == id_cliente), None)
        if cliente:
            self.abrir_formulario(cliente)

    def eliminar_cliente(self):
        """Elimina el registro seleccionado de la lista y actualiza el archivo persistente."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Seleccione un cliente para eliminar.")
            return
        id_cliente = str(self.tree.item(seleccion)['values'][0])
        # Filtrado de lista por comprensión para eliminar el objeto
        self.clientes = [c for c in self.clientes if c.identificador != id_cliente]
        persistencia.guardar_clientes(self.clientes)
        self.actualizar_lista()

    def ver_beneficio(self):
        """Demuestra el polimorfismo llamando al método obtener_beneficios() de la subclase correspondiente."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Seleccione un cliente de la lista.")
            return
        id_cliente = str(self.tree.item(seleccion)['values'][0])
        for c in self.clientes:
            if c.identificador == id_cliente:
                messagebox.showinfo(f"Beneficios de {c.nombre}", c.obtener_beneficios())
                break

    def actualizar_lista(self):
        """Limpia el Treeview y lo vuelve a poblar con la lista actualizada de objetos."""
        for row in self.tree.get_children():
            self.tree.delete(row)
        for c in self.clientes:
            # Uso de __class__.__name__ para mostrar el tipo dinámicamente
            self.tree.insert("", tk.END, values=(c.identificador, c.nombre, c.__class__.__name__, c.email))