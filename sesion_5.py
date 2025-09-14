# # bucles anidados, tablas y patrones utiles.
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i * j}")
#     print()

# coordenadas cartecianas.

# for fila in range(1, 4):
#     for col in range(1, 4):
#         print(f"({fila}, {col})", end=" ")
#     print()

#rectangulo de asteriscos al que le vamos a pasar alto x ancho

# alto = int(input("ingresar el valor del alto: "))
# ancho = int(input("ingresar el valor del ancho: "))

# for i in range(alto):
#     for j in range(ancho):
#         fila = fila + "*"
#     print(fila)
    

# n = 5
# for i in range(1, n+1):
#     linea = ""
#     for j in range(i):
#         linea = linea + "#"
#     print(linea)


# n = 16
# for i in range (1, n+1):
#     espacios = ""
#     signos = ""
#     for e in range(n - i):
#         espacios = espacios + " "
#     for s in range(i):
#         signos = signos + "#" 
#     print(espacios + signos)  


#contructor de tablas interactivo
while True:
    print("\n1) ver tabla de multiplicar NXM")   
    print("0) salir") 
    op = input("opción: ").strip()
    if op == "0":
        break
    elif op == "1":
        n = int(input("ingresar las filas (n): "))
        m = int(input("ingresar las columnas (m): "))
        for i in range(1, n+1):
            for j in range(1, m+1):
                print(i*j, end="\t")
            print()
    else:
        print("invalida")        
    
    
                     
    