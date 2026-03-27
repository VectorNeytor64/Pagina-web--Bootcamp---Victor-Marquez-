import matplotlib.pyplot as plt
import os

# Crear la carpeta de imágenes si no existe para evitar errores
folder_path = 'imagenes pizza'
if not os.path.exists(folder_path):
    os.makedirs(folder_path)

# Datos de ejemplo (puedes cambiarlos por los reales)
pizzas = ['Jamón y Queso', 'Hawaiana', 'Criolla']
ventas = [78, 95, 64] # Totales acumulados entre Enero y Marzo (máximo 100)
colores = ['#3498db', '#f1c40f', '#2ecc71']

# 1. Gráfico de Columnas
plt.figure(figsize=(6, 4))
plt.bar(pizzas, ventas, color=colores)
plt.title('Ventas Totales por Sabor (Enero - Marzo)')
plt.xlabel('Sabores')
plt.ylabel('Cantidad Vendida')
plt.tight_layout()
plt.savefig(os.path.join(folder_path, 'grafico_ventas_barras.png'), transparent=True)
plt.close()

# 2. Gráfico de Pastel
plt.figure(figsize=(6, 4))
plt.pie(ventas, labels=pizzas, autopct='%1.1f%%', colors=colores, startangle=140)
plt.title('Distribución de Ventas (Enero - Marzo)')
plt.axis('equal') 
plt.tight_layout()
plt.savefig(os.path.join(folder_path, 'grafico_ventas_pastel.png'), transparent=True)
plt.close()

print("Gráficos generados exitosamente en la carpeta 'imagenes pizza/'")