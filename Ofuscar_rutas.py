import re
import random
import string

# Función para generar una cadena aleatoria que ofusca la ruta
def generar_ofuscada():
    # Generar una cadena aleatoria de 10 caracteres
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

# Función para verificar si una ruta tiene una extensión de archivo
def tiene_extension(ruta):
    # Definimos las extensiones comunes de archivo
    extensiones = ['.txt', '.json', '.doc', '.pdf', '.jpg', '.png', '.html', '.py', '.css', '.js', '.cpp', '.exe']
    return any(ruta.endswith(ext) for ext in extensiones)

# Función para encontrar y reemplazar las rutas
def ofuscar_rutas(texto):
    # Expresión regular para detectar rutas de tipo Windows o Linux
    patron = r'([a-zA-Z]:\\(?:[a-zA-Z0-9_ -]+\\)*[a-zA-Z0-9_ -]+(?:\.[a-zA-Z0-9]+)?)|(/(?:[a-zA-Z0-9_ -]+/)*[a-zA-Z0-9_ -]+(?:\.[a-zA-Z0-9]+)?)'
    
    # Buscar todas las rutas en el texto
    rutas_encontradas = re.findall(patron, texto)

    # Crear un diccionario para almacenar las rutas originales y su versión ofuscada
    rutas_ofuscadas = {}

    # Reemplazar las rutas encontradas por sus versiones ofuscadas
    for ruta in rutas_encontradas:
        # Elegir la ruta encontrada (puede ser una ruta Windows o Linux)
        ruta = ''.join(ruta).strip()

        # Identificar la última carpeta o archivo (lo que no se debe ofuscar)
        if '\\' in ruta:  # Si es una ruta tipo Windows
            partes = ruta.split('\\')
        else:  # Si es una ruta tipo Linux
            partes = ruta.split('/')

        # El último elemento es el archivo o carpeta que no se debe ofuscar
        nombre_final = partes[-1]
        partes_restantes = partes[:-1]

        # Si no tiene extensión, ofuscamos toda la ruta
        if not tiene_extension(ruta):
            ruta_ofuscada = '\\'.join([generar_ofuscada() for _ in partes]) if '\\' in ruta else '/'.join([generar_ofuscada() for _ in partes])
        else:
            # Ofuscar el resto de la ruta (excepto el archivo final)
            ruta_ofuscada = '\\'.join([generar_ofuscada() for _ in partes_restantes]) if '\\' in ruta else '/'.join([generar_ofuscada() for _ in partes_restantes])

            # Añadir el nombre final de la carpeta/archivo
            ruta_ofuscada = ruta_ofuscada + ('\\' + nombre_final if '\\' in ruta else '/' + nombre_final)

        # Guardar la ruta ofuscada en el diccionario si no ha sido ofuscada previamente
        if ruta not in rutas_ofuscadas:
            rutas_ofuscadas[ruta] = ruta_ofuscada

        # Reemplazar la ruta en el texto original por la ofuscada
        texto = texto.replace(ruta, rutas_ofuscadas[ruta])

    return texto

# Permite al usuario ingresar varias líneas de texto
def capturar_texto():
    print("\n*****************\nIntroduce el texto (escribe '_FIN' para ofuscar o '_Exit' para salir):\n*****************\n")
    lineas = []
    
    while True:
        linea = input()
        if linea.strip().upper() == '_EXIT':  # Si el usuario escribe '_Exit', se termina la aplicación
            return '_EXIT'
        if linea.strip().upper() == '_FIN':  # Si el usuario escribe '_FIN', se termina la captura
            break
        lineas.append(linea)
    
    # Unir las líneas con saltos de línea
    return '\n'.join(lineas)

# Bucle principal
while True:
    # Capturar el texto del usuario
    texto_original = capturar_texto()
    if texto_original == '_EXIT':
        print("Saliendo de la aplicación...")
        break

    print("\n*****************\nTexto introducido:\n*****************\n")
    print(texto_original)

    # Procesar el texto
    texto_ofuscado = ofuscar_rutas(texto_original)

    # Mostrar el resultado
    print("\n*****************\nTexto ofuscado:\n*****************\n")
    print(texto_ofuscado)