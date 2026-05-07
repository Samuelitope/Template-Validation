
def suma():

    opr = ["suma","resta","multiplicacion","division"]


    while True:

        print("=" * 50)
        print("Calculadora".center(50))
        print("=" * 50)
        print("Operations")

        for i, operaciones in enumerate(opr, start=1):
            print(f"{i}. {operaciones}")
            continue
        try: 
            b = input(f"Ingresa la operacion a realizar: ")
            a = int(input("Escribe un numero: "))
            c = int(input("Escribe un numero: "))
             

            if b == "1":
                print(f"Resultado: {a + c}")
            elif b == "2":
                print(f"Resultado {a-b}")
            elif b == "3":
                print(f"Resultado: {a*c}")
            elif b == "4":
                if c == 0:
                    print("no se puede dividir entre 0")
                elif c != 0:
                    print(f"Resultado {a%c}")
            else:
                print("error")

        except ValueError:
            print("Datos invalidos ")
                
                
        reiniciar = input("\n¿Deseas volver a iniciar sesión? Y/N: ").lower()
        if reiniciar != "y":
            break

            
if __name__ == "__main__":
    suma()
  









