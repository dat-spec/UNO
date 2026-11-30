#UNO
Juego de UNO básico en consola, de un jugador contra la computadora. Proyecto integrador de TC1038 (Fundamentos de programación).

Repositorio:https://github.com/dat-spec/UNO

#Cómo se juega

Cada jugador empieza con 7 cartas. En tu turno escribes el color y el número de una carta que tengas, y debe coincidir en color o en número con la carta de la mesa. Si no coincide, robas una carta. Gana quien se quede primero sin cartas. No incluye cartas especiales (+2, +4, cambio de color)
#Archivos
Se necesita el programa principal juego_uno.py
La biblioteca propia que es cartas_uno.py que contiene las funciones color_al_azar, color_de_texto, repartir_mazo, mostrar_mazo y robar_carta
El juego también escribe el archivo txt donde se guarda el historial de partidas
#Dependencias

Python 3.10 o superior ya que  el menú usa match.
La biblioteca colorama la cual se instala con:
pip install colorama

#Pasos para ejecutar el programa 
Descargar o copiar el programa desde el repositorio o por la tarea y tener todos los programas juntos en una carpeta para que estos puedan servir 
Instalar la biblioteca Colorama para que se muestren los colores en las palabras (en este caso para las cartas)
Correr el programa en un IDE de python o en la terminal.

#Notas
 Los colores se ven en una terminal; en el editor Thonny no se ven.
 El color se escribe como `rojo`, `amarillo`, `azul` o `verde`, y el número como dígito. Si se escribe una letra donde va un número, el programa se va a marcar un error
