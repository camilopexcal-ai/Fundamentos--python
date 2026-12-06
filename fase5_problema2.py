# problema 2: promociones en el menu de un restaurante
# Nombre: Camilo Armando Lopez
# Curso: Fundamentos de Programacion - 213022
# Fase 5: Evaluacion Final POA

menu = [
    ["Ensalada Cesar", "Entrante", 18000],
    ["Sopa de verduras", "Entrante", 12000],
    ["Bistec a la parrilla", "Plato principal", 45000],
    ["Pasta carbonara", "Plato principal", 32000],
    ["Pastel de chocolate", "Postre", 15000],
    ["Helado de vainilla", "Postre", 8000],
]

categoria_objetivo = "Plato principal"
umbral_precio = 30000
descuento = 0.15


def calcular_precio_final(precio_base, categoria):
    """Calcula el precio con descuento si cumple las condiciones."""
    if categoria.strip() == categoria_objetivo and precio_base > umbral_precio:
        return precio_base * (1 - descuento)
    return precio_base


print("=" * 60)
print("Menu del restaurante con promociones")
print("=" * 60)
print(f"Categoria con descuento: {categoria_objetivo}")
print(f"Umbral de precio: ${umbral_precio:,.0f}")
print(f"Descuento aplicado: {descuento * 100:.0f}%")
print("=" * 60)

for nombre, categoria, precio_base in menu:
    precio_final = calcular_precio_final(precio_base, categoria)
    print(
        f"{nombre:<25} | Categoria: {categoria:<15} "
        f"| Precio Base: ${precio_base:,.0f} "
        f"| Precio Final: ${precio_final:,.0f}"
    )

print("=" * 60)
print("Calculo de promociones finalizado")
