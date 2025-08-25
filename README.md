# Torres de Hanói con Búsqueda (IA)

## Participantes
- Elías Kably 
- Elias Penhos

## Descripción del problema
El clásico problema de **Torres de Hanói** consiste en mover una pila de discos de una torre origen a una torre destino, usando una torre auxiliar, con las siguientes reglas:

1. Solo se puede mover **un disco a la vez**.  
2. Nunca se puede colocar un disco grande sobre uno más pequeño.  

El objetivo es encontrar la **secuencia mínima de movimientos** para transferir todos los discos.  

En este proyecto modelamos Hanói como un **problema de búsqueda**, y usamos **BFS (Breadth-First Search)** para garantizar la solución óptima (mínimo número de pasos).

## Archivos incluidos
- `hanoi.py` → Implementación del algoritmo de búsqueda.  
- `hanoi.txt` → Configuración de ejemplo (3 discos, origen A, meta C).  
- `hanoi2.txt` → Configuración de ejemplo (5 discos, origen A, meta C).  

## Cómo correr el código

### En la terminal
1. Abre una terminal en la carpeta del proyecto.  
2. Asegúrate de tener Python 3 instalado.  
3. Ejecuta el programa indicando el archivo de configuración:
   python3 hanoi.py hanoi.txt
o bien:
  python3 hanoi.py hanoi2.txt

## Observación
Para N discos, el número de movimientos óptimos es 2^N - 1.
