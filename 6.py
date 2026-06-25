#Sistema de bibliotecas 
import random

libros = []
clientes = []

def mostrar_libros():
    for i, libro in enumerate(libros, start=1):
        print(f"\nLibro {i}")
        print(f"Nombre: {libro['Nombre']}")
        print(f"Autor: {libro['Autor']}")
        print(f"Codigo: {libro['ID']}")
        print(f"Estado: {libro['Estado']}")

def prestar_libros():
    print("""
          INGRESE OPCION
          
          1. DEVOLVER
          2. PRESTAR""")
    opcion = input()
    if opcion == "1":
        code = int(input("INGRESE CODIGO DE LIBRO : "))
        for libro in libros:
            if libro['ID'] == code:
                if libro['Estado'] == "Prestado":
                    libro['Estado'] = "Disponible"
                    print("LIBRO DEVUELTO CORRECTAMENTE...")
                else:
                    print("ESE LIBRO YA ESTABA DISPONIBLE...")
    if opcion == "2":
        code = int(input("INGRESE CODIGO DE LIBRO : "))
        for libro in libros:
            if libro['ID'] == code:
                if libro['Estado'] == "Disponible":
                    libro['Estado'] = "Prestado"
                    print("LIBRO PRESTADO CORRECTAMENTE...")



def registrar_libros():
    print("REGISTRE EL LIBRO")
    nombre = input("Nombre : ")
    autor = input("Autor : ")
    codigo = random.randint(10000,99999)
    libro = {
        "Nombre":nombre,
        "Autor":autor,
        "ID":codigo,
        "Estado":"Disponible"
    }
    libros.append(libro)
    print("LIBRO REGISTRADO CON EXITO...")



while True:
    print("""
    1. MOSTRAR LIBROS DISPONIBLES
    2. PRESTAR O DEVOLVER LIBROS
    3. REGISTRAR LIBROS""")
    
    opc = input("ELIGA UNA OPCION : ")
    if opc == "1":
        mostrar_libros()
    elif opc =="2":
        prestar_libros()
    elif opc =="3":
        registrar_libros()
    else:
        print("ERROR")

