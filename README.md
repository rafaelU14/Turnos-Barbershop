# Script de Gestión de Turnos para Barbería (Consola)

Este es un script de Python diseñado para agendar turnos de clientes en una barbería. La aplicación se ejecuta en la consola, interactuando con el usuario para recopilar información y almacenarla de forma persistente en un archivo de valores separados por punto y coma (`.csv`).

## Características

* **Aplicación de Consola:** La interacción con el usuario se realiza a través de la terminal, usando la función `input()` para recopilar los datos del cliente.
* **Gestión de Archivos CSV:** Lee y añade nuevas filas a un archivo CSV (`barberia.csv`) para mantener un registro de los turnos agendados.
* **Detección de Codificación:** Utiliza la biblioteca `chardet` para detectar automáticamente la codificación del archivo, lo que hace al script más robusto y compatible con diferentes formatos.
* **Manejo de Errores:** Incluye manejo de excepciones para errores comunes como `FileNotFoundError`, `UnicodeDecodeError` y `PermissionError`, informando al usuario sobre cualquier problema.
* **Ciclo de Agendamiento Continuo:** El script se ejecuta en un bucle infinito, lo que permite al usuario agendar múltiples turnos uno tras otro sin necesidad de reiniciar el programa.

## Uso

1.  Asegúrate de tener el archivo `barberia.csv` en la ruta especificada en el script.
2.  Ejecuta el script de Python en tu terminal.
3.  Ingresa los datos solicitados (nombre, número, turno, barbero, cédula y servicio) cada vez que el programa lo pida.
4.  Cada vez que completes los datos, el script agregará una nueva fila al archivo CSV y te mostrará el contenido actualizado del archivo.
