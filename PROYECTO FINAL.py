#PROGRAMA CONCESIONARIO
Autos = []
DineroEntregado=[]
# SOLICITAR CONTRASEÑA
contraseña="CARR2026"
password=input("Ingresa la contraseña: ")
if password==contraseña:
    print("¡BIENVENIDO AL CONCESIONARIO!")
    opMenu = 0
    while opMenu != 11:
        # RF1 MENU PRINCIPAL
        print("=====MENU PRINCIPAL=====")
        print("1. Agregar Auto")
        print("2. Comprar Auto")
        print("3. Ver Autos")
        print("4. Buscar Auto")
        print("5. Modificar Auto")
        print("6. Eliminar Auto")
        print("7. Contar Autos")
        print("8. Ordenar Autos")
        print("9. Buscar por Marca")
        print("10. Reporte General")
        print("11. Salir")
        opMenu = int(input("Que opcion deseas: "))
        if opMenu == 1:
            # RF2 AGREGAR REGISTROS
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
        elif opMenu == 2:
            # COMPRAR AUTO
            print("==COMPRAR AUTO==")
            if (Autos) == 0:
                print("==NO HAY AUTOS DISPONIBLES==")
            else:
                for auto in Autos:
                     print("=====================")
                     print("Propietario:", auto["Propietario"])
                     print("Marca:", auto["Marca"])
                     print("Modelo:", auto["Modelo"])
                     print("Año:", auto["Año"])
                     print("Precio:", auto["Precio"])
                propietario=input("Ingresa el propietario del auto: ")
                marca=input("Ingresa la marca del auto: ")
                modelo=input("Ingresa el modelo del auto: ")
                encontrado = False
                for auto in Autos:
                    if auto["Marca"] == marca and auto["Propietario"] == propietario and auto["Modelo"] == modelo:
                        encontrado = True
                        print("==AUTO ENCONTRADO==")
                        print("El precio del auto es de:",auto["Precio"])
                        Precio=float(input("Ingresa el dinero que vas a entregar: "))
                        if Precio >= auto["Precio"]:
                            print("==COMPRA EXITOSA==")
                            cambio=Precio - auto["Precio"]
                            print("Tu cambio es:",cambio)
                            DineroEntregado.append(auto["Precio"])
                            Autos.remove(auto)
                        else:
                            print("==COMPRA NO EXITOSA==")
                            print("DINERO INSUFICIENTE")
                if encontrado == False:
                    print("==AUTO NO ENCONTRADO==")
        elif opMenu == 3:
            # RF3 CONSULTAR AUTOS
            print("==VER AUTOS==")
            if (Autos) == 0:
                print("NO HAY AUTOS REGISTRADOS")
            else:
                for auto in Autos:
                    print("=====================")
                    print("Propietario:", auto["Propietario"])
                    print("Marca:", auto["Marca"])
                    print("Modelo:", auto["Modelo"])
                    print("Año:", auto["Año"])
                    print("Precio:", auto["Precio"])
        elif opMenu == 4:
            # RF4 BUSCAR AUTOS
            print("==BUSCAR AUTOS==")
            propietario=input("Ingresa el nombre del propietario: ")
            marca=input("Ingresa la marca: ")
            modelo=input("Ingresa el modelo: ")
            encontrado = False
            for auto in Autos:
                if auto["Propietario"] == propietario and auto["Marca"] == marca and auto["Modelo"] == modelo:
                    print("==AUTO ENCONTRADO==")
                    print("Propietario:", auto["Propietario"])
                    print("Marca:", auto["Marca"])
                    print("Modelo:", auto["Modelo"])
                    print("Año:", auto["Año"])
                    print("Precio:", auto["Precio"])
                    encontrado = True
            if encontrado == False:
                print("==AUTO NO ENCONTRADO==")
        elif opMenu == 5:
            # RF5 MODIFICAR AUTOS
            print("==MODIFICAR AUTO==")
            propietario=input("Ingresa el propietario del auto: ")
            marca=input("Ingresa la marca: ")
            modelo=input("Ingresa el modelo: ")
            encontrado = False
            for auto in Autos:
                if auto["Propietario"] == propietario and auto["Marca"] == marca and auto["Modelo"] == modelo:
                    encontrado = True
                    print("==AUTO ENCONTRADO==")
                    print("Ingresa los nuevos datos")
                    auto["Propietario"]=input("Nuevo propietario: ")
                    auto["Marca"]=input("Nueva marca: ")
                    auto["Modelo"]=input("Nuevo modelo: ")
                    auto["Año"]=input("Nuevo año: ")
                    auto["Precio"]=float(input("Nuevo precio: "))
                    print("==AUTO MODIFICADO CORRECTAMENTE==")
            if encontrado == False:
                print("==AUTO NO ENCONTRADO==")
        elif opMenu == 6:
            # RF6 ELIMINAR AUTOS
            print("==ELIMINAR AUTO==")
            propietario=input("Ingresa el propietario: ")
            marca=input("Ingresa la marca: ")
            modelo=input("Ingresa el modelo: ")
            encontrado = False
            for auto in Autos:
                if auto["Propietario"] == propietario and auto["Marca"] == marca and auto["Modelo"] == modelo:
                    encontrado = True
                    Autos.remove(auto)
                    print("==AUTO ELIMINADO CORRECTAMENTE==")
            if encontrado == False:
                print("==AUTO NO ENCONTRADO==")
        elif opMenu == 7:
            # RF7 CONTAR AUTOS
            print("==CONTAR AUTOS==")
            total = (Autos)
            print("Cantidad de autos registrados:",total)
        
        elif opMenu == 8:
          # RF8 ORDENAR AUTOS
            print("==ORDENAR AUTOS POR PRECIO==")
            if len(Autos) == 0:
             print("NO HAY AUTOS PARA ORDENAR")
            else:
             # AYUDA DE IA
             for i in range(len(Autos)):
              for j in range(i+1, len(Autos)):
                if Autos[i]["Precio"] > Autos[j]["Precio"]:
                    cambio = Autos[i]
                    Autos[i] = Autos[j]
                    Autos[j] = cambio
                print("==AUTOS ORDENADOS CORRECTAMENTE==")
              for auto in Autos:
               print("---------------------")
               print("Marca:", auto["Marca"])
               print("Modelo:", auto["Modelo"])
               print("Precio:", auto["Precio"])
        elif opMenu == 9:
            # RF9 BUSQUEDA POR MARCA
            print("==BUSCAR POR MARCA==")
            marca=input("Ingresa la marca que deseas buscar: ")
            encontrado = False
            for auto in Autos:
                if auto["Marca"] == marca:
                    print("---------------------")
                    print("Propietario:",auto["Propietario"])
                    print("Marca:",auto["Marca"])
                    print("Modelo:",auto["Modelo"])
                    print("Año:",auto["Año"])
                    print("Precio:",auto["Precio"])
                    encontrado = True
            if encontrado == False:
                print("NO HAY AUTOS DE ESA MARCA")
        elif opMenu == 10:
            # RF10 REPORTE GENERAL
            print("==REPORTE GENERAL==")
            total = (Autos)
            dinero = sum(DineroEntregado)
            print("Autos disponibles:",total)
            print("Autos vendidos:",(DineroEntregado))
            print("Dinero obtenido por ventas:",dinero)
            print("==AUTOS DISPONIBLES==")
            for auto in Autos:
                print("---------------------")
                print("Marca:",auto["Marca"])
                print("Modelo:",auto["Modelo"])
                print("Precio:",auto["Precio"])
        elif opMenu == 11:
            # RF11 SALIR DEL SISTEMA
            print("===SALIENDO DEL PROGRAMA===")
        else:
            print("OPCION NO VALIDA")
else:
    print("===CONTRASEÑA INCORRECTA===")