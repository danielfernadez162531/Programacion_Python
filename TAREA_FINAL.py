
# Matriz con los productos del restaurante
menu = [
    ["Hamburguesa", "Comidas", 18000],
    ["Pizza", "Comidas", 25000],
    ["Gaseosa", "Bebidas", 12000],
    ["Jugo natural", "Bebidas", 8000],
    ["Ensalada", "Vegetales", 15000],
    ["Agua", "Bebidas", 11000]
]

# Funcion para calcular el precio final
def calcular_precio_final(producto):

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Condiciones para aplicar el descuento
    if categoria == "Bebidas" and precio_base > 10000:
        precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los productos y sus precios
print("MENU DEL RESTAURANTE")
print("-----------------------------------")

for producto in menu:

    nombre = producto[0]
    precio_base = producto[2]

    precio_final = calcular_precio_final(producto)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))
    print("-----------------------------------")
