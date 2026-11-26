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
        print("5. Dinero")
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
                print("==NO HAY AUTOS DISPONIBLES==")
            else:
                print("==CARROS DISPONILBLES==")
                print("Propietario: ",Propietario,
                      "Marca:", Marca,
                      "Modelo:",Modelo,
                      "Año:", Año,
                      "Precio:", Precio)
                (" ")
                print(input("Ingresa la marca y el propietario que deseas comprar: "))
                if Marca == Marca and Propietario == Propietario and Modelo == Modelo:
                        print("==AUTO ENCONTRADO==")
                        print("El precio del auto es de:",Precio)
                        Precio=int(input("Ingresa el dinero que vas a entregar: "))
                        print("Dinero entregado: ",Precio)
                        if Precio == Precio:
                            print("==COMPRA EXITOSA==")
                            Autos.remove(auto)
                            print(DineroEntregado.append(Precio))
                        else:
                            print("==COMPRA NO EXIOSA==")
                else:
                    print("==COMPRA NO EXITOSA==")
        elif opMenu ==3:
            print("==VER AUTOS==")
            print(Autos)
        elif opMenu ==4:
            print("==BUSCAR AUTOS==")
            print(input("Ingresa el nombre del propietario, marca y modelo del carro que deseas buscar: "))
            if Marca == Marca and Propietario == Propietario and Modelo == Modelo:
                print("==AUTO ENCONTRADO==")
                print("Propietario: ",Propietario)
                print("Marca:", Marca)
                print("Modelo:",Modelo)
        elif opMenu ==5:
            print("==DINERO TOTAL==")
            print(DineroEntregado)
        elif opMenu == 6:
            print("==SALIENBDO DEL PROGRAMA==")
else:
    print("===CONTRASEÑA INCORRECTA===")
