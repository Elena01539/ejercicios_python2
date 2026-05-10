x=int(input("Ingrese un numero: "))
y=int(input("Ingrese otro numero: "))
suma=x+y
resta=x-y
mul=x*y
div=x/y
eleccion=str(input("Ingrese la operacion que quiera realizar: "))
if eleccion=="suma":
    print("La suma es ",suma)
else:
    if eleccion=="resta":
        print("La resta es ",resta)
    else:
        if eleccion=="multiplicacion":
            print("la multiplicacion es ",mul)
        else:
            if eleccion=="division":
                print("la division es ",div)
