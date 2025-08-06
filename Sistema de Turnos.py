import csv
import chardet

def detectar_codificacion(ruta_archivo):
    try:
        with open(ruta_archivo, 'rb') as f:
            return chardet.detect(f.read())['encoding']
    except FileNotFoundError:
        return None

def leer_csv(ruta_archivo, codificacion):
    try:
        with open(ruta_archivo, "r", encoding=codificacion, newline='') as archivo_entrada:
            lector = csv.reader(archivo_entrada, delimiter=";")
            return list(lector)
    except FileNotFoundError:
        return None
    except UnicodeDecodeError:
        print(f"Error de decodificación al leer con la codificación {codificacion}.")
        return None

def escribir_csv(ruta_archivo, datos, codificacion):
    try:
        with open(ruta_archivo, "w", encoding=codificacion, newline='') as archivo_salida:
            escritor = csv.writer(archivo_salida, delimiter=";")
            escritor.writerows(datos)
            return True
    except Exception as e:
        print(f"Ocurrió un error al escribir el archivo: {e}")
        return False

def main():
    ruta_archivo = "C:\\Users\\rafae\\Desktop\\Proyecto Integrador\\barberia.csv"

    codificacion = detectar_codificacion(ruta_archivo)
    if not codificacion:
        return

    datos = leer_csv(ruta_archivo, codificacion)
    if datos is None:
        return


    print("\n--- Datos del cliente ---")
    nuevo_nombre = input("Ingrese su nombre: ")
    nuevo_numero = input("Ingrese su número: ")
    nuevo_turno = input("Ingrese su turno deseado: ")
    nuevo_barbero = input("Ingrese su barbero: ")
    nueva_cedula = input("Ingrese su cédula: ")
    nuevo_servicio = input("Qué servicio desea?: ")

    nueva_fila = [nuevo_nombre, nueva_cedula, nuevo_numero, nuevo_turno, nuevo_barbero, nuevo_servicio]
    
    datos.append(nueva_fila)

    if escribir_csv(ruta_archivo, datos, codificacion):
        print("\nTurno agendado exitosamente.")
        
        for fila in datos:
            print(fila)

while True:
    main()