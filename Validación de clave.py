clave_correcta = "python123"
intentos = 0

while intentos < 3:
    clave = input("Ingresa la clave: ")
    if clave == clave_correcta:
        print("Acceso permitido ✅")
        break
    else:
        intentos += 1
        print("Clave incorrecta.")
else:
    print("Acceso denegado 🚫")
