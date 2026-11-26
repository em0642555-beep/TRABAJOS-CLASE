# PROGRAMA CONCESIONARIO
Autos = []
DineroEntregado=[]
contraseña="CARR2026"
password=input("Ingresa la contraseña: ")
if password==contraseña:
    print("BIENVENIDO AL CONCESIONARIO")
    opMenu = 0
    while opMenu != 5:
        print("-----MENU PRINCIPAL-----")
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
            print("      ")
        elif opMenu == 2:
            print("==COMPRAR AUTO==")
            if (Autos==0):
                print("No hay autos")
            else:
                print("==CARROS DISPONILBLES==")
                print("Propietario: ",Propietario,
                      "Marca:", Marca,
                      "Modelo:",Modelo,
                      "Año:", Año,
                      "Precio:", Precio)
                (" ")
                print(input("Ingresa el nombre la marca y el modelo que deseas comprar: "))
                if Marca == Marca:
                    print((input("Ingresa el monto a pagar: ",Precio)))
                    DineroEntregado.append(float(input("Cantidad de dinero entregado: ")))
                    if Precio == DineroEntregado[-1]:
                        print("==COMPRA EXITOSA==")
                        Autos.remove(Autos)
                        print(Autos)
                else:
                    print("==COMPRA NO EXITOSA==")
        elif opMenu ==3:
            print("==VER AUTOS==")
            print(Autos)
        elif opMenu ==4:
            print("==BUSCAR AUTOS==")
            print(input("Ingresa el nombre del carro que deseas buscar"))
            print(Autos)

else:
    print("===CONTRASEÑA INCORRECTA===")
