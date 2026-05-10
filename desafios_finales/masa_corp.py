peso=int(input("Ingrese su peso: "))
altura=float(input("Ingrese su altura:"))
IMC=peso*(altura**2)
if IMC==(18.5):
    print("normal")
else:
    if IMC<(18.5):
        print("bajo")
    else:
        if IMC>(20.5):
            print("sobrepeso")
