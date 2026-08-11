import tkinter as tk
from gui import AplicacionClientes

if __name__ == "__main__":
    # Creamos la ventana principal
    root = tk.Tk()
    
    # Instanciamos nuestra aplicación GUI
    app = AplicacionClientes(root)
    
    # Iniciamos el bucle principal de Tkinter
    root.mainloop()