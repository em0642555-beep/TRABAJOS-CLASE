#PRORAMA DE UNA CONSENARIO
opMenu=[]
Autos=[]
CONTRASEÑA="CARR2026"
password=input("Ingresa la contraseña: ")
if(password==CONTRASEÑA):
   print("=====BIENVENIDO AL CONSENSIONARIO=====")
else:
   print("==CONTRASEÑA INCORRECTA==")
while True:
   print("======SISTEMA DE AUTOS======")
   print("-----Menu principal-----")
   print(" ")
   print("1. Agreagr Auto")
   print("2. Comprar Auto")
   print("3. Ver autos")
   print("4. Salir")
   print(" ")
   opMenu=int(input("Ingresa la opcion que deseas: "))
   if opMenu ==1:
     i=0
     print("-----AGREGAR AUTO-----")
     print(input("1. Propretario: "))
     print(input("2. Marca: "))
     print(input("3. Modelo: "))
     print(input("4. Año: "))
     print(input("5. Precio: "))
     (" ")
     print("===AUTO AGREGADO CORRECTAMENTE===")
     Autos.append
     Autos=[]
   if opMenu ==2:
     i=0
     print("-----COMPRAR AUTO-----")
     print("¿Que auto te gustria comprar?")
