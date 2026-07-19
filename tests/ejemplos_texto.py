"""
Textos de prueba realistas para probar Lector Fácil.

Estos ejemplos representan lecturas e instrucciones típicas de nivel escolar
en Educación Básica Especial (EBE).
"""

EJEMPLOS = [
    # 1) Instrucción de rutina de aula
    (
        "Rutina en el aula",
        "Los niños entran al aula, se sientan en la fila y escuchan con atención "
        "a la profesora antes de empezar la clase de matemática."
    ),

    # 2) Lectura corta de comprensión
    (
        "El paseo al parque",
        "Ayer fuimos al parque con mamá. Jugamos con la pelota, tomamos agua fría "
        "y comimos una manzana bajo el árbol. Después volvimos a casa muy felices."
    ),

    # 3) Instrucción de tarea
    (
        "Instrucción de la tarea",
        "Saca tu cuaderno rojo, abre en la página diez, escribe tu nombre en la "
        "parte de arriba y resuelve los ejercicios uno, dos y tres."
    ),
]


if __name__ == "__main__":
    for titulo, texto in EJEMPLOS:
        print(f"\n=== {titulo} ===\n{texto}")
