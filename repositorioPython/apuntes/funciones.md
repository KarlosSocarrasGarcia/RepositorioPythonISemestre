# Funciones y métodos principales de Python

## 1. Funciones integradas (built-in)

### Numéricas
- abs(x): valor absoluto  
- round(x, n): redondea  
- pow(a, b): potencia  
- divmod(a, b): cociente y residuo  
- sum(iterable): suma total  
- min(...): mínimo  
- max(...): máximo  

### Longitud
- len(obj): longitud  

### Iteración
- range(start, stop, step): secuencia de números  
- enumerate(iterable): índice y valor  
- zip(a, b): combina iterables  
- map(func, iterable): aplica función  
- filter(func, iterable): filtra elementos  

### Conversión de tipos
- int(x)  
- float(x)  
- str(x)  
- bool(x)  
- list(x)  
- tuple(x)  
- set(x)  
- dict(x)  

### Lógica
- all(iterable): todos verdaderos  
- any(iterable): al menos uno verdadero  

### Otros
- type(obj): tipo  
- id(obj): identificador  
- print(): imprimir  
- input(): entrada de usuario  
- open(): abrir archivos  
- help(): ayuda  
- dir(obj): listar atributos  

## 2. Métodos de strings

- lower(): convierte a minúsculas  
- upper(): convierte a mayúsculas  
- capitalize(): primera letra en mayúscula  
- title(): formato título  
- strip(): elimina espacios  
- replace(a, b): reemplaza texto  
- split(): divide en lista  
- join(iterable): une elementos  
- find(sub): busca posición  
- startswith(sub): inicia con  
- endswith(sub): termina con  
- isdigit(): verifica si es número  
- isalpha(): solo letras  
- isalnum(): letras y números  

## 3. Métodos de listas

- append(x): agrega elemento  
- extend(iterable): agrega varios  
- insert(i, x): inserta en posición  
- remove(x): elimina valor  
- pop(i): elimina por índice  
- clear(): vacía lista  
- index(x): obtiene índice  
- count(x): cuenta ocurrencias  
- sort(): ordena lista  
- reverse(): invierte orden  
- copy(): copia lista  

## 4. Métodos de diccionarios

- get(clave): obtiene valor  
- keys(): devuelve claves  
- values(): devuelve valores  
- items(): pares clave-valor  
- update(dic): actualiza  
- pop(clave): elimina elemento  
- clear(): vacía diccionario  

## 5. Métodos de conjuntos

- add(x): agrega elemento  
- remove(x): elimina elemento  
- discard(x): elimina sin error  
- pop(): elimina elemento aleatorio  
- clear(): vacía conjunto  

### Operaciones
- union(otro)  
- intersection(otro)  
- difference(otro)  

## 6. Archivos

- read(): lee contenido  
- readline(): lee una línea  
- readlines(): lee todas las líneas  
- write(texto): escribe  
- close(): cierra archivo  