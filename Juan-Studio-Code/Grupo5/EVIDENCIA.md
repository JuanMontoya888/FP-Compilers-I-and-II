# Evidencia de validacion - Grupo 5

Generado por `python Grupo5/run_grupo5.py`.

*TM* = salida real del simulador sobre el `.tm` generado. *TAC* = salida de un interprete independiente sobre el `.ci` generado.


---

## Programa 1 - Cilindro (secuencial)

### Codigo fuente
```c
// Programa 1 - Estructura SECUENCIAL: area y volumen de un cilindro
// Entrada : radio, altura (reales)
// Salida  : area (2*pi*r*h), luego volumen (pi*r^2*h)
main {
    float radio, altura;
    float pi = 3.14159;
    float volumen, area;

    cin >> radio;
    cin >> altura;

    volumen = pi * radio ^ 2 * altura;
    area = 2 * pi * radio * altura;

    cout << "Area: " << area;
    cout << "Volumen: " << volumen;
}
```

### Codigo intermedio (.ci)
```
pi = 3.14159
read radio
read altura
t1 = radio ^ 2
t2 = pi * t1
t3 = t2 * altura
volumen = t3
t4 = 2 * pi
t5 = t4 * radio
t6 = t5 * altura
area = t6
write "Area: "
write area
write "Volumen: "
write volumen
```

### Casos de prueba

| # | Entradas | Esperado | Obtenido (TM) | Obtenido (TAC) | Resultado |
|---|----------|----------|---------------|----------------|-----------|
| 1 | `[2, 5]` | `[62.832, 62.832]` | `[62.832, 62.832]` | `[62.8318, 62.8318]` | OK |
| 2 | `[1.5, 4]` | `[37.6992, 28.2744]` | `[37.6992, 28.2744]` | `[37.6991, 28.2743]` | OK |
| 3 | `[0, 10]` | `[0, 0]` | `[0.0, 0.0]` | `[0.0, 0.0]` | OK |
| 4 | `[10, 0.5]` | `[31.416, 157.08]` | `[31.416, 157.08]` | `[31.4159, 157.0795]` | OK |


---

## Programa 2 - Aumento de sueldo (selectiva doble)

### Codigo fuente
```c
// Programa 2 - Estructura SELECTIVA DOBLE: aumento de sueldo
// Entrada : sueldo
// Regla   : sueldo < 1000  -> aumento 15%;  en caso contrario -> 12%
// Salida  : nuevo sueldo
main {
    float sueldo, nuevo;

    cin >> sueldo;

    if (sueldo < 1000) {
        nuevo = sueldo * 1.15;
    } else {
        nuevo = sueldo * 1.12;
    }

    cout << "Nuevo sueldo: " << nuevo;
}
```

### Codigo intermedio (.ci)
```
read sueldo
t1 = sueldo < 1000
if_false t1 goto L1
t2 = sueldo * 1.15
nuevo = t2
goto L2
L1:
t3 = sueldo * 1.12
nuevo = t3
L2:
write "Nuevo sueldo: "
write nuevo
```

### Casos de prueba

| # | Entradas | Esperado | Obtenido (TM) | Obtenido (TAC) | Resultado |
|---|----------|----------|---------------|----------------|-----------|
| 1 | `[800]` | `[920]` | `[920.0]` | `[920.0]` | OK |
| 2 | `[1000]` | `[1120]` | `[1120.0]` | `[1120.0]` | OK |
| 3 | `[999.99]` | `[1149.9885]` | `[1149.9885]` | `[1149.9885]` | OK |
| 4 | `[1500]` | `[1680]` | `[1680.0]` | `[1680.0]` | OK |
| 5 | `[0]` | `[0]` | `[0.0]` | `[0.0]` | OK |


---

## Programa 3 - Facultades menores (selectiva anidada)

### Codigo fuente
```c
// Programa 3 - Estructura SELECTIVA MULTIPLE / ANIDADA: facultades menores
// Convencion de carrera (el lenguaje no tiene strings como dato):
//   1 = Economia   2 = Computacion   3 = Administracion   4 = Contabilidad
// Reglas:
//   Economia       : semestre >= 6 y promedio >= 8.8
//   Computacion    : semestre >  6 y promedio >  8.5
//   Administracion : semestre >  5 y promedio >  8.5
//   Contabilidad   : semestre >  5 y promedio >  8.5
// Salida si es aceptado: matricula, carrera, 1   (si no, no imprime nada)
main {
    int matricula, carrera, semestre;
    float promedio;
    int aceptado = 0;

    cin >> matricula;
    cin >> carrera;
    cin >> semestre;
    cin >> promedio;

    if (carrera == 1) {
        if (semestre >= 6 && promedio >= 8.8) {
            aceptado = 1;
        }
    } else {
        if (carrera == 2) {
            if (semestre > 6 && promedio > 8.5) {
                aceptado = 1;
            }
        } else {
            if (carrera == 3) {
                if (semestre > 5 && promedio > 8.5) {
                    aceptado = 1;
                }
            } else {
                if (carrera == 4) {
                    if (semestre > 5 && promedio > 8.5) {
                        aceptado = 1;
                    }
                }
            }
        }
    }

    if (aceptado == 1) {
        cout << "Matricula: " << matricula;
        cout << "Carrera: " << carrera;
        cout << "Aceptado: " << aceptado;
    }
}
```

### Codigo intermedio (.ci)
```
aceptado = 0
read matricula
read carrera
read semestre
read promedio
t1 = carrera == 1
if_false t1 goto L1
t2 = semestre >= 6
t3 = promedio >= 8.8
t4 = t2 && t3
if_false t4 goto L3
aceptado = 1
L3:
goto L2
L1:
t5 = carrera == 2
if_false t5 goto L4
t6 = semestre > 6
t7 = promedio > 8.5
t8 = t6 && t7
if_false t8 goto L6
aceptado = 1
L6:
goto L5
L4:
t9 = carrera == 3
if_false t9 goto L7
t10 = semestre > 5
t11 = promedio > 8.5
t12 = t10 && t11
if_false t12 goto L9
aceptado = 1
L9:
goto L8
L7:
t13 = carrera == 4
if_false t13 goto L10
t14 = semestre > 5
t15 = promedio > 8.5
t16 = t14 && t15
if_false t16 goto L11
aceptado = 1
L11:
L10:
L8:
L5:
L2:
t17 = aceptado == 1
if_false t17 goto L12
write "Matricula: "
write matricula
write "Carrera: "
write carrera
write "Aceptado: "
write aceptado
L12:
```

### Casos de prueba

| # | Entradas | Esperado | Obtenido (TM) | Obtenido (TAC) | Resultado |
|---|----------|----------|---------------|----------------|-----------|
| 1 | `[2021001, 1, 6, 8.8]` | `[2021001, 1, 1]` | `[2021001, 1, 1]` | `[2021001, 1, 1]` | OK |
| 2 | `[2021002, 1, 5, 9.5]` | `[]` | `[]` | `[]` | OK |
| 3 | `[2021003, 1, 6, 8.7]` | `[]` | `[]` | `[]` | OK |
| 4 | `[2021004, 2, 7, 8.6]` | `[2021004, 2, 1]` | `[2021004, 2, 1]` | `[2021004, 2, 1]` | OK |
| 5 | `[2021005, 2, 6, 8.9]` | `[]` | `[]` | `[]` | OK |
| 6 | `[2021006, 2, 7, 8.5]` | `[]` | `[]` | `[]` | OK |
| 7 | `[2021007, 3, 6, 8.6]` | `[2021007, 3, 1]` | `[2021007, 3, 1]` | `[2021007, 3, 1]` | OK |
| 8 | `[2021008, 3, 5, 9.9]` | `[]` | `[]` | `[]` | OK |
| 9 | `[2021009, 4, 6, 8.51]` | `[2021009, 4, 1]` | `[2021009, 4, 1]` | `[2021009, 4, 1]` | OK |
| 10 | `[2021010, 4, 6, 8.5]` | `[]` | `[]` | `[]` | OK |
| 11 | `[2021011, 5, 9, 10]` | `[]` | `[]` | `[]` | OK |


---

## Programa 4 - Mayor y menor de N enteros (repetitiva)

### Codigo fuente
```c
// Programa 4 - Estructura REPETITIVA: mayor y menor de N enteros
// Entrada : N, seguido de N enteros
// Salida  : mayor, luego menor   (si N <= 0 no imprime nada)
main {
    int n, x, mayor, menor;
    int i = 1;

    cin >> n;

    if (n > 0) {
        cin >> x;
        mayor = x;
        menor = x;

        while (i < n) {
            cin >> x;
            if (x > mayor) {
                mayor = x;
            }
            if (x < menor) {
                menor = x;
            }
            i++;
        }

        cout << "Mayor: " << mayor;
        cout << "Menor: " << menor;
    }
}
```

### Codigo intermedio (.ci)
```
i = 1
read n
t1 = n > 0
if_false t1 goto L1
read x
mayor = x
menor = x
L2:
t2 = i < n
if_false t2 goto L3
read x
t3 = x > mayor
if_false t3 goto L4
mayor = x
L4:
t4 = x < menor
if_false t4 goto L5
menor = x
L5:
t5 = i + 1
i = t5
goto L2
L3:
write "Mayor: "
write mayor
write "Menor: "
write menor
L1:
```

### Casos de prueba

| # | Entradas | Esperado | Obtenido (TM) | Obtenido (TAC) | Resultado |
|---|----------|----------|---------------|----------------|-----------|
| 1 | `[5, 3, 9, -2, 7, 4]` | `[9, -2]` | `[9, -2]` | `[9, -2]` | OK |
| 2 | `[1, 42]` | `[42, 42]` | `[42, 42]` | `[42, 42]` | OK |
| 3 | `[3, 5, 5, 5]` | `[5, 5]` | `[5, 5]` | `[5, 5]` | OK |
| 4 | `[4, -8, -3, -10, -1]` | `[-1, -10]` | `[-1, -10]` | `[-1, -10]` | OK |
| 5 | `[0]` | `[]` | `[]` | `[]` | OK |


---

## Programa 5 - Produccion de vino (repetitiva anidada)

### Codigo fuente
```c
// Programa 5 - Estructura REPETITIVA anidada: produccion de vino
// Entrada : N (anios) y, por cada anio, los litros de los 5 tipos de vino.
// No hay arreglos/matrices: se usan acumuladores escalares t1..t5 y un
// ciclo interno sobre el tipo de vino (j = 1..5).
// Orden de salida:
//   b) por cada anio: total de litros del anio                (N valores)
//   a) total de cada tipo de vino t1..t5                      (5 valores)
//   c) anio con mayor produccion del tipo 2, y esos litros    (2 valores)
//   d) primer anio sin produccion del tipo 3 (si existe)      (0 o 1 valor)
main {
    int n, anio, j, v, total_anio;
    int t1 = 0, t2 = 0, t3 = 0, t4 = 0, t5 = 0;
    int max2 = 0 - 1;
    int anio_max2 = 0;
    int anio_sin3 = 0;

    cin >> n;
    anio = 1;

    while (anio <= n) {
        total_anio = 0;
        j = 1;
        while (j <= 5) {
            cin >> v;
            total_anio = total_anio + v;

            if (j == 1) { t1 = t1 + v; }
            if (j == 2) {
                t2 = t2 + v;
                if (v > max2) {
                    max2 = v;
                    anio_max2 = anio;
                }
            }
            if (j == 3) {
                t3 = t3 + v;
                if (v == 0 && anio_sin3 == 0) {
                    anio_sin3 = anio;
                }
            }
            if (j == 4) { t4 = t4 + v; }
            if (j == 5) { t5 = t5 + v; }

            j++;
        }
        cout << "Total anio: " << total_anio;
        anio++;
    }

    cout << "Total tipo 1: " << t1;
    cout << "Total tipo 2: " << t2;
    cout << "Total tipo 3: " << t3;
    cout << "Total tipo 4: " << t4;
    cout << "Total tipo 5: " << t5;
    cout << "Anio max tipo 2: " << anio_max2;
    cout << "Litros max tipo 2: " << max2;

    if (anio_sin3 > 0) {
        cout << "Anio sin tipo 3: " << anio_sin3;
    }
}
```

### Codigo intermedio (.ci)
```
t1 = 0
t2 = 0
t3 = 0
t4 = 0
t5 = 0
t6 = 0 - 1
max2 = t6
anio_max2 = 0
anio_sin3 = 0
read n
anio = 1
L1:
t7 = anio <= n
if_false t7 goto L2
total_anio = 0
j = 1
L3:
t8 = j <= 5
if_false t8 goto L4
read v
t9 = total_anio + v
total_anio = t9
t10 = j == 1
if_false t10 goto L5
t11 = t1 + v
t1 = t11
L5:
t12 = j == 2
if_false t12 goto L6
t13 = t2 + v
t2 = t13
t14 = v > max2
if_false t14 goto L7
max2 = v
anio_max2 = anio
L7:
L6:
t15 = j == 3
if_false t15 goto L8
t16 = t3 + v
t3 = t16
t17 = v == 0
t18 = anio_sin3 == 0
t19 = t17 && t18
if_false t19 goto L9
anio_sin3 = anio
L9:
L8:
t20 = j == 4
if_false t20 goto L10
t21 = t4 + v
t4 = t21
L10:
t22 = j == 5
if_false t22 goto L11
t23 = t5 + v
t5 = t23
L11:
t24 = j + 1
j = t24
goto L3
L4:
write "Total anio: "
write total_anio
t25 = anio + 1
anio = t25
goto L1
L2:
write "Total tipo 1: "
write t1
write "Total tipo 2: "
write t2
write "Total tipo 3: "
write t3
write "Total tipo 4: "
write t4
write "Total tipo 5: "
write t5
write "Anio max tipo 2: "
write anio_max2
write "Litros max tipo 2: "
write max2
t26 = anio_sin3 > 0
if_false t26 goto L12
write "Anio sin tipo 3: "
write anio_sin3
L12:
```

### Casos de prueba

| # | Entradas | Esperado | Obtenido (TM) | Obtenido (TAC) | Resultado |
|---|----------|----------|---------------|----------------|-----------|
| 1 | `[3, 10, 20, 30, 40, 50, 5, 60, 0, 15, 25, 7, 60, 0, 1, 2]` | `[150, 105, 70, 22, 140, 30, 56, 77, 2, 60, 2]` | `[150, 105, 70, 22, 140, 30, 56, 77, 2, 60, 2]` | `[150, 105, 70, 22, 140, 30, 56, 77, 2, 60, 2]` | OK |
| 2 | `[1, 1, 2, 3, 4, 5]` | `[15, 1, 2, 3, 4, 5, 1, 2]` | `[15, 1, 2, 3, 4, 5, 1, 2]` | `[15, 1, 2, 3, 4, 5, 1, 2]` | OK |
| 3 | `[2, 0, 0, 0, 0, 0, 0, 7, 0, 0, 0]` | `[0, 7, 0, 7, 0, 0, 0, 2, 7, 1]` | `[0, 7, 0, 7, 0, 0, 0, 2, 7, 1]` | `[0, 7, 0, 7, 0, 0, 0, 2, 7, 1]` | OK |
| 4 | `[0]` | `[0, 0, 0, 0, 0, 0, -1]` | `[0, 0, 0, 0, 0, 0, -1]` | `[0, 0, 0, 0, 0, 0, -1]` | OK |

