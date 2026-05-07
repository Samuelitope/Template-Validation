#crear lista vacia luego crear cuantos numeros van a estar en la lista pedirle los numeros al usuario
#agregarlos a la lista vacia despues descir mayor a menor

numeros = []
print("Wrinte 5 numbers")
for i in range(5):
    num = int(input(">>: "))
    numeros.append(num)
    
print(f"{numeros} your list")