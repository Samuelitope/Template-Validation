
def menu():

    opr = ["suma","resta","multiplicacion","division"]

    print("Calculate")
    for i, operaciones in enumerate(opr, start=1):
        o = (f"{i}. {operaciones}")
        print(o)


        try: 
            a = int(input("Escribe un numero: "))
            b = input(f"\nIngresa la operacion a realizar: ")
            c = int(input("\nEscribe un numero: "))


            if b not in opr:
                print("No hay operaciones")

            elif b == "suma":
                    print(f"Resultado: {a}+{c}")
            elif b == "resta":
                    print(f"Resultado {a} - {b}")
            elif b == "multiplicacion":
                print(f"Resultado: {a}*{c}")
            elif b == "division":
                if c == 0:
                    print("no se puede dividir entre 0")
                elif c != 0:
                    print(f"Resultado {a}%{c}")
        except ValueError:

            print("Datos invalidos ")
            
    return
        

    
menu()