#open("ruta archivo", "modo")
#read ---> "r" ---> Leer archivos
#write ---> "w" ---> Escribir (Sobrescribir)
#append ---> "a" ---> Escribir (Agregar al final)

archivo = open("datos.txt", "r")
#contenido = archivo.read()
#contenido = archivo.readline()
contenido = archivo.readlines()
print(contenido)
archivo.close()

#Abrir el archivo

with open("datos.txt", "r") as archivo:
    contenido = archivo.readlines()
    print(contenido)

#Sobre escrive el archivo

with open("datos.txt", "w") as archivo:
    archivo.write("Texto desde python")

# Esto agrega al final
with open("datos.txt", "a") as archivo:
    archivo.write("Texto desde python")