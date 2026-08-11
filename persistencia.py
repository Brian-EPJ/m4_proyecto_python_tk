# persistencia.py
import os
from modelo import ClienteRegular, ClientePremium, ClienteCorporativo

ARCHIVO_DATOS = "clientes.txt"

def guardar_clientes(lista_clientes):
    """Guarda la lista de objetos cliente en un archivo .txt."""
    try:
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
            for cliente in lista_clientes:
                archivo.write(cliente.a_texto() + "\n")
    except Exception as e:
        print(f"Error al guardar datos: {e}")

def cargar_clientes():
    """Lee el archivo .txt y retorna una lista de objetos instanciados."""
    clientes = []
    if not os.path.exists(ARCHIVO_DATOS):
        return clientes

    try:
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            for linea in lineas:
                datos = linea.strip().split(",")
                if len(datos) >= 6:
                    identificador, tipo, nombre, email, telefono, direccion = datos[:6]
                    dato_extra = datos[6] if len(datos) > 6 else ""
                    
                    if tipo == "ClienteRegular":
                        cliente = ClienteRegular(identificador, nombre, email, telefono, direccion)
                    elif tipo == "ClientePremium":
                        cliente = ClientePremium(identificador, nombre, email, telefono, direccion, dato_extra)
                    elif tipo == "ClienteCorporativo":
                        cliente = ClienteCorporativo(identificador, nombre, email, telefono, direccion, dato_extra)
                    else:
                        continue
                    
                    clientes.append(cliente)
    except Exception as e:
        print(f"Error al cargar datos: {e}")
        
    return clientes