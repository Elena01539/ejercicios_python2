usuario=str(input("Ingresa tu nombre de usuario:"))
clave=str(input("Ingresa tu clave:"))
if (usuario=="admin") and (clave=="1234"):
    print("Acceso permitido")
else:
    print("Acceso denegado")
