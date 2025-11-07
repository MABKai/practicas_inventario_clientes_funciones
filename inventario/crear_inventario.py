import csv

# Lista de clientes
productos = [
    {'nombre': 'Strelitzia Reginae', 'codigo': 10, 'precio': 105000, 'stock': 100, 'categoria': 'Exterior' },
    {'nombre': 'Strelitzia Nicolai', 'codigo': 11, 'precio': 145000, 'stock': 8,'categoria': 'Exotica' },
]

# Nombre del archivo CSV
nombre_archivo = 'inventario.csv'

# Abrir el archivo en modo escritura
with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
    # Definir los nombres de las columnas (encabezados)
    nombres_columnas = ['nombre', 'codigo', 'precio', 'stock', 'categoria']
    escritor_csv = csv.DictWriter(archivo_csv, fieldnames=nombres_columnas)

    # Escribir la fila de encabezado
    escritor_csv.writeheader()

    # Escribir los datos de cada cliente
    for producto in productos:
        # Crear un nuevo diccionario con la dirección expandida
        fila = {
            'nombre': producto['nombre'],
            'codigo': producto['codigo'],
            'precio': producto['precio'],
            'stock': producto['stock'],
            'categoria': producto['categoria']
        }
        escritor_csv.writerow(fila)

print(f"Archivo '{nombre_archivo}' creado exitosamente.")