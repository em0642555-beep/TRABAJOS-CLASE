# PROGRAMA CONCESIONARIO
Autos = []
DineroEntregado=[]
contraseña="CARR2026"
password=input("Ingresa la contraseña: ")
if password==contraseña:
    print("BIENVENIDO AL CONCESIONARIO")
    opMenu = 0
    while opMenu != 6:
        print("-----MENU PRINCIPAL-----")
        print("1. Agregar Auto")
        print("2. Comprar Auto")
        print("3. Ver Autos")
        print("4. Buscar Auto")
        print("5. Dinero")
        print("6. Salir")
        opMenu = int(input("Que opcion deseas: "))
        if opMenu == 1:
            print("==AGREGAR AUTO==")
            Propietario=input("Nombre del propietario: ")
            Marca=input("Marca del auto: ")
            Modelo=input("Modelo: ")
            Año=input("Año: ")
            Precio=float(input("Precio: "))
            auto = {
                "Propietario": Propietario,
                "Marca": Marca,
                "Modelo": Modelo,
                "Año": Año,
                "Precio": Precio,
            }
            Autos.append(auto)
            print("=====AUTO AGREGADO CORRECTAMENTE=====")
            print("      ")
        elif opMenu == 2:
            print("==COMPRAR AUTO==")
            if (Autos) == 0:
                print("==NO HAY AUTOS DISPONIBLES==")
            else:
                print("==CARROS DISPONILBLES==")
                for auto in Autos:
                     print("=====================")
                     print("Propietario:", auto["Propietario"])
                     print("Marca:", auto["Marca"])
                     print("Modelo:", auto["Modelo"])
                     print("Año:", auto["Año"])
                     print("Precio:", auto["Precio"])
                     print("=====================")
                propietario=input("Ingresa el propietario del auto: ")
                marca=input("Ingresa la marca del auto: ")
                modelo=input("Ingresa el modelo del auto: ")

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
        elif opMenu == 3:
                    print("==VER AUTOS==")
                    if (Autos) == 0:
                        print("NO HAY AUTOS REGISTRADOS")
                    else:
                        for auto in Autos:
                            print("----------------------")
                            print("Propietario:", auto["Propietario"])
                            print("Marca:", auto["Marca"])
                            print("Modelo:", auto["Modelo"])
                            print("Año:", auto["Año"])
                            print("Precio:", auto["Precio"])
        elif opMenu ==4:
           print("==BUSCAR AUTOS==")
           propietario = input("Ingresa el nombre del propietario: ")
           marca = input("Ingresa la marca: ")
           modelo = input("Ingresa el modelo: ")
        elif opMenu == 5:
                    print("==DINERO TOTAL==")
                    total = sum(DineroEntregado)
                    print("Dinero obtenido por ventas:", DineroEntregado)
        elif opMenu == 6:
                    print("===SALIENDO DEL PROGRAMA===")
else:
    print("===CONTRASEÑA INCORRECTA===")
