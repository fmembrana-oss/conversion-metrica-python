
    # Paso 1: Solicitar al usuario las medidas de la pieza del mueble.

medida_pieza_cm = float(input("Ingrese la medida de la pieza del mueble (en cms): "))

    # Paso 2: Convertir la medida de centímetros a pulgadas.

medida_en_pulgadas = medida_pieza_cm / 2.54

    # Paso 3: Mostrar el resultado al usuario.

print("La medida de la pieza del mueble en pulgadas es:", medida_en_pulgadas)
