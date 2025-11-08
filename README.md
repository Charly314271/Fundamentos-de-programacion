Programa de Resolución de Ecuaciones de Segundo Grado

Este programa en Python resuelve ecuaciones de segundo grado (cuadráticas) del tipo
y = a x^2 + b x + c y brinda varias herramientas de análisis sobre la función.


Al iniciar, el programa solicita por consola los coeficientes a, b y c de la ecuación. Luego muestra un menú interactivo con las siguientes opciones:

1. Resolver la ecuación cuadrática para y = 0:
   - Calcula y muestra todas las soluciones posibles para x, sean reales o complejas.
   - Detecta y gestiona casos especiales: ecuación lineal, infinitas soluciones, o sin solución.
2. Evaluar la función en un número:
   - Permite ingresar cualquier valor para x y calcula el correspondiente y.
3. Evaluar la función en un intervalo:
   - Solicita los extremos de un intervalo [a, b] y evalúa la función en 7 valores aleatorios del intervalo.
   - Muestra cada resultado en pantalla.
4. Calcular la simetría, vértice y concavidad:
   - Calcula y muestra el eje de simetría x = -b/(2a), el vértice de la parábola (x_v, y_v), y si es cóncava hacia arriba o hacia abajo.
   - Informa si la función es lineal, no cuadrática.
5. Calcular la pendiente de la tangente en un punto:
   - Solicita un valor x = M y calcula la pendiente de la tangente en ese punto.
6. Intersección con otra parábola (opcional):
   - Permite ingresar coeficientes de otra parábola y calcula sus puntos de intersección (si existen).
7. Salir:
   - Finaliza el programa.



Cómo usarlo

1. Ejecuta el programa en tu terminal o consola:
   python archivo_cuadratica.py
2. Ingresa los coeficientes que se te soliciten cuando inicie el programa.
3. Elige la opción de menú que desees y sigue las instrucciones para obtener resultados.
4. Puedes repetir opciones tantas veces como quieras; el programa solo termina cuando eliges la opción de salir.

 Mejoras: 



1.  gráfica
   - Permitir la visualización de la gráfica de la función cuadrática , mostrando el vértice, las raíces y el eje de simetría si el usuario lo desea.


3. Almacenamiento 
   - Añadir una función que permita guardar los resultados y el historial de operaciones a un archivo de texto para su posterior revisión.

   - Ofrecer la opción de resolver varias ecuaciones en una sola sesión sin reiniciar el programa.


