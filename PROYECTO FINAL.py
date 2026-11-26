# PROGRAMA CONCESIONARIO
Autos = []
contraseña="CARR2026"
password=input("Ingresa la contraseña: ")
if password==contraseña:
    print("BIENVENIDO AL CONCESIONARIO")
    opMenu = 0
    while opMenu != 7:
        print("----- MENU PRINCIPAL -----")
        print("1. Agregar Auto")
        print("2. Comprar Auto")
        print("3. Ver Autos")
        print("4. Buscar Auto")
        print("5. Salir")
        opMenu = int(input("Que opcion deseas: "))
        if opMenu == 1:
            print("==AGREGAR AUTO==")
            Propietario=input("Nombre del propietario: ")
            Marca=input("Marca del auto: ")
            Modelo=input("Modelo: ")
            Año=input("Año: ")
            Precio=(input("Precio: "))
            auto = {
                "Propietario": Propietario,
                "Marca": Marca,
                "Modelo": Modelo,
                "Precio": Precio,
            }
            Autos.append(auto)
            print("=====AUTO AGREGADO CORRECTAMENTE=====")
        elif opMenu == 2:
            print("==COMPRAR AUTO==")
            if (auto==0):
                print("No hay autos")
            else:
                print("==CARROS DISPONILBLES==")
                
else:
    print("===CONTRASEÑA INCORRECTA===")
