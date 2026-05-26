# Aplicación para aplicar 15% de descuento a un producto_menu si cumple con una categoria y supera un precio
# Mayra Alejandra Cordoba Robledo
# ECBTI - 213022_562
# FUNDAMENTOS DE PROGRAMACIÓN - (213022A_2201)
# Universidad Nacional abierta y a distancia-UNAD
# Código Fuente: autoría propia

"""
Problema 2: Se gestionan los precios de un menú de restaurante. El menú se representa como una matriz: [Nombre del Producto, Categoría, Precio Base].
Se requiere una funcionalidad para aplicar una promoción a productos específicos.

Requisitos de Desarrollo
- Matriz: Crear una matriz con al menos 6 productos de diversas categorías.
- Módulos: Se requiere un módulo (función) para calcular el precio final de un producto.
- Lógica de Negocio:
    ✓ Aplicar un 15% de descuento si el producto cumple con la categoría objetivo, específica y su precio base es mayor a un umbral definido.
    ✓ Mantener el precio base si no se cumplen las condiciones.
- Salida: Mostrar cada producto, su precio base y el precio final con la promoción aplicada.
"""

#El menú se representa como una matriz: [Nombre del Producto, Categoría, Precio Base].
menu = [
    ["Tostadas jovita", "Entrada", 39000],
    ["Frijolada", "Tipico", 29000],
    ["Sancocho", "Tipico", 47000],
    ["Chicharron", "Entrada", 39000],
    ["Lulada", "Bebidas", 16000],
    ["Ajiaco", "Tipico", 37000],
    ["Chuleta", "Tipico", 35000],
    ["Sangría", "Bebidas", 25000]
]

categoria_definida = "Tipico" # Categoría para aplicar al descuento
umbral_definido = 30000 # Precio mínimo para aplicar el descuento

# Función para calcular el precio final con descuento si el producto del menú cumple con la categoría y supera el umbral de precio
def calcular_precio_final(umbral_definido,categoria_definida, producto_menu = menu): #La función recibe el producto del menú, el umbral definido y la categoría definida como parámetros
    
    # Verificar si el producto del menú pertenece a la categoría definida y si su precio base supera el umbral de precio definido para aplicar el descuento
    # El parametro producto_menu es una lista que contiene el nombre del producto, la categoría y el precio base.
    # El parámetro umbral_definido es el valor del umbral de precio para aplicar el descuento
    # El parámetro categoria_definida es la categoría para la cual se aplicará el descuento.

    if producto_menu[1] == categoria_definida: # Se verifica si el producto del menú pertenece a la categoría definida (en este caso "Tipico")

        if producto_menu[2] >= umbral_definido:# Si el producto del menú cumple con la categoría definida, entonces se valida si supera el umbral de precio definido (en este caso 30000)

            precio_final = producto_menu[2] - (producto_menu[2] * 0.15) # Se aplica un descuento del 15% al precio base para calcular el precio final
            estado = "Descuento aplicado" # Se asigna el estado "Descuento aplicado" si el producto del menú cumple con ambas condiciones para aplicar el descuento (pertenece a la categoría definida y supera el umbral de precio)
        else:       
            precio_final = producto_menu[2] # Si el producto del menú cumple con la categoría pero no supera el umbral de precio, el precio final es igual al precio base sin descuento
            estado = "N/A descuento" # Es de la categoría, pero no superó el precio mínimo para aplicar el descuento
    else:
        precio_final = producto_menu[2] # Si el producto del menú no pertenece a la categoría definida, el precio final es igual al precio base sin descuento
        estado = "N/A descuento" # No es de la categoría, por lo tanto no se aplica el descuento

    return precio_final, estado # La función devuelve el precio final, que puede ser el precio base sin descuento o el precio con descuento aplicado, dependiendo de si el producto del menú cumple con las condiciones para aplicar el descuento o no.

print("=" * 100) # Imprime el carácter "=" repetido 100 veces para crear una línea visualmente atractiva al inicio de la sección de información del menú.
print(" " * 32 + "CARBONES Y PARRILLA COCINA TIPICA" + " " * 28) # Imprime el título "CARBONES Y PARRILLA COCINA TIPICA" centrado en la línea, con espacios adicionales a ambos lados para mejorar la presentación visual.
print("-" * 100) # Imprime el carácter "-" repetido 100 veces para crear una línea visualmente atractiva al inicio de la sección de información del menú.

# Imprime los encabezados de las columnas para la tabla de productos del menú, con formato de alineación a la izquierda (<) y espacios adicionales para mejorar la presentación visual.
print(f"{"PRODUCTO":<20} | {"CATEGORIA":<15} | {"PRECIO BASE":<17} | {"PRECIO FINAL":<15} | {"ESTADO":<20}")
 
print("-" * 100) # Imprime el carácter "-" repetido 100 veces para crear una línea visualmente atractiva al inicio de la sección de información del menú.


# Itera a través de cada producto en el menú, representado como una lista que contiene el nombre del producto, la categoría y el precio base.
# luego se imprime la información del producto en formato de tabla con los detalles del precio base, precio final y estado del descuento aplicado o no aplicado.
for producto_menu in menu: 
    
    # Se llama a la función calcular_precio_final para obtener el precio final del producto del menú, pasando el producto_menu, el umbral_definido y la categoria_definida como argumentos.
    precio_final, estado = calcular_precio_final(umbral_definido,categoria_definida, producto_menu) 
    
    # Se imprime la información del producto del menú en formato de tabla, con el nombre del producto, la categoría, el precio base, el precio final y el estado del descuento aplicado o no aplicado.
    # El formato de impresión utiliza alineación a la izquierda (<) para cada columna, con espacios adicionales para mejorar la presentación visual.
    # El precio final se formatea para mostrar sin decimales utilizando ":.0f" en la cadena de formato.
    print(f"{producto_menu[0]:<20} | {producto_menu[1]:<15} | $ {producto_menu[2]:<15} | $ {precio_final:<13.0f} | {estado:<20}")

# Imprime el carácter "=" repetido 100 veces para crear una línea visualmente atractiva al final de la sección de información del menú
# seguido de un salto de línea (\n) para separar visualmente esta sección de cualquier contenido adicional que pueda seguir.    
print("=" * 100 + "\n")
