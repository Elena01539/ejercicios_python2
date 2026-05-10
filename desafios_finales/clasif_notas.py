num=int(input("Ingrese su nota: "))
if (num==100) or (num>=90):
    print("A")
else:
    if (num<90) and (num>=80):
         print("B")
    else:
        if(num<80)and (num>=65):
             print("C")
        else:
            if (num<65)and (num>=60):
                print("D")
            else:
                print("F")