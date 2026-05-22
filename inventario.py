# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de artículos
inventario = [
    [101, "Teclado", 3, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 2, 5],
    [104, "Impresora", 1, 4],
    [105, "USB", 20, 15]
]


print("====================================")
print("   LISTA DE PEDIDOS DE INVENTARIO")
print("====================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print("------------------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock Actual:", stock_actual)
    print("Stock Mínimo:", stock_minimo)
    print("Cantidad a Pedir:", cantidad_pedir)

print("------------------------------------")
print("Fin del reporte")