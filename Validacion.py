
IVA = 0.19
RECARGO_LUJO = 0.05
CATEGORIAS = ["Producto basico (Sin IVA)", 
              "Producto estándar (IVA 19%)", 
              "Producto de lujo (IVA 19% + Recargo 5%)"]


def calcular_valor_producto():
    print("=" * 50)
    print("Validacion de Precio por Categoria".center(50))
    print("=" * 50)

    while True:        
        
        entrada = input("\nIngrese el precio del producto o presione 'Q' para salir: ")
        
        #Opcion para salir dezl bucle
        if entrada.lower() == "q":
            print("╰┈➤Saliendo..:")
            break
        # R1: Captura y validación del precio
        try:
            precio_base = int(entrada)
            if precio_base > 0:                   
                print(f"\nPrecio capturado: ${precio_base:,.2f}.") #Agregamos centavos y separamos los miles
            elif precio_base <= 0:
                print("Error: El precio debe ser mayor a cero.")
                continue
        except ValueError:
            print("Error: Ingrese un valor numérico válido.")
            continue
            #Creamos Bucle para asegurar q se elija una categoria valida
            
        while True:
            # R2: Captura de categoría
            for i, nombres in enumerate(CATEGORIAS, start=1):
                print(f"{i}. {nombres}")
                
            try:
                categoria = input("\nSeleccione la categoría (1, 2 o 3): ")

                # R3: Estructuras de decisión para calcular el valor final
                if categoria == "1":
                    valor_final = precio_base
                    tipo = CATEGORIAS[0]
                elif categoria == "2":
                    valor_final = precio_base + (precio_base * IVA)
                    tipo = CATEGORIAS[1]                   
                elif categoria == "3":
                    # IVA 19% + Recargo 5% sobre el precio base
                    valor_final = precio_base + (precio_base * IVA) + (precio_base * RECARGO_LUJO)
                    tipo = CATEGORIAS[2]
                else:
                    print("Error: Código de categoría inválido.")
                    break 

                # R4: Resultados y salida del bucle de categorias
                print(f"\n--- Resumen de Facturación ---")
                print(f"Categoria capturada: {tipo}")
                print(f"Precio Base: ${precio_base:,.2f}")
                print(f"Valor Final a pagar: ${valor_final:,.2f}")
                print("-" * 30)
                
            except ValueError:
                break


# Ejecución del programa
if __name__ == "__main__":
    calcular_valor_producto()