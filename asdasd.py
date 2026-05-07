print("--------------------------------")

while True:
    a = input("Write your name: ")

    try:
        float(a)  # si puede convertirse a número
        print("Eso no es un nombre, intenta de nuevo")
    except ValueError:
        print(f"Your name is {a}")
    
    break