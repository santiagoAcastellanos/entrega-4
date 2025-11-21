suma = 0
while True:
    num = int(input("Ingresa un número (0 para salir): "))
    if num == 0:
        break
    if num < 0:
        continue
    suma += num
print("La suma de los positivos es:", suma)
