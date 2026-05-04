# Sistema de Análisis Académico

**Maestría en Ciencia de Datos - UNAJ**  
**Instituto de Ingeniería y Agronomía**

---

## 📋 Descripción

Sistema de análisis académico orientado a objetos que procesa calificaciones de studentss desde un archivo CSV, realiza cálculos estadísticos y genera reportes visuales del rendimiento académico en seis asignaturas clave:

- Programación
- Bases de Datos
- Análisis Estadístico
- Arquitecturas en la Nube
- Aprendizaje Automático
- Captura de Información

---

## 🎯 Funcionalidades

### 1. Lectura y Procesamiento de Datos
- Carga de datos desde archivo CSV con normalización automática de columnas
- Manejo de variantes en nombres de columnas (acentos, espacios, mayúsculas)
- Validación y conversión de tipos de datos numéricos

### 2. Modelado Orientado a Objetos
- **Clase `Student`**: Representa studentss con sus calificaciones
  - Cálculo de promedio individual
  - Determinación de estado académico (aprobado/reprobado)
  - Análisis de estado por materia
  
- **Clase `Subject`**: Representa asignaturas con código y nombre

- **Clase `AcademicHistory`**: Historial académico por materia y año

### 3. Análisis Académico
- **Promedio individual**: Por students en todas las asignaturas
- **Estado académico**: Según umbral de aprobación (≥ 6)
- **Estadísticas generales**:
  - Promedio por asignatura
  - Porcentaje de aprobación general
  - Identificación de asignatura con mayor/menor rendimiento

### 4. Presentación de Resultados
- Reportes individuales detallados por students
- Estadísticas comparativas entre asignaturas
- Gráfico de barras con promedios por asignatura (PNG)
- Indicadores visuales de aprobación/reprobación

---

## 🏗️ Estructura del Proyecto

```
tp-programacion/
├── main.py                 # Programa principal
├── Student.py              # Clase students
├── Subject.py              # Clase Asignatura
├── AcademicHistory.py      # Clase Historial Académico
├── FileHelper.py           # Funciones de lectura y normalización CSV
├── CalcHelper.py           # Funciones de cálculo y visualización
├── data.csv                # Datos de entrada
├── reporte_promedios.png   # Gráfico generado (output)
└── README.md               # Este archivo
```

---

## 📊 Formato del CSV

El archivo `data.csv` debe contener las siguientes columnas:

```csv
Nombre, apellido, programación, bases_d_datos, estadística, Arq_nube, Ap_automático, cap_información
Ana,García,8,7,9,6,10,4
Carlos,Rodríguez,5,6,7,2,2,9
Elena,Martínez,9,9,8,2,6,7
```

**Nota**: El sistema normaliza automáticamente variaciones en los nombres de columnas (acentos, espacios, mayúsculas/minúsculas).

---

## 🚀 Instalación y Uso

### Requisitos

- Python 3.7 o superior
- Bibliotecas:
  ```bash
  pip install pandas matplotlib numpy
  ```

### Ejecución

```bash
python3 main.py
```

### Salida Esperada

1. **Consola**: Reportes individuales y estadísticas generales
2. **Archivo PNG**: Gráfico de barras `reporte_promedios.png`
3. **Ventana gráfica**: Visualización interactiva del gráfico

---

## 📈 Ejemplo de Salida

```
======================================================================
          SISTEMA DE ANÁLISIS ACADÉMICO
        Maestría en Ciencia de Datos - UNAJ
======================================================================

[1/4] Leyendo y procesando archivo CSV...
Archivo cargado exitosamente: 3 studentss encontrados

[2/4] Creando objetos Student...
3 studentss procesados correctamente

[3/4] Calculando estadísticas del grupo...
Estadísticas calculadas

[4/4] Generando reportes...

============================================================
students: Ana García
------------------------------------------------------------
Calificaciones por materia:
  Programación                  :  8
  Bases de Datos                :  7
  Análisis Estadístico          :  9
  ...
------------------------------------------------------------
Promedio General: 7.33
Estado Académico: Aprobado
============================================================

📊 PROMEDIOS POR ASIGNATURA:
  Programación                       :  7.33  [Aprobada]
  Bases de Datos                     :  7.33  [Aprobada]
  ...

📈 PORCENTAJE DE APROBACIÓN GENERAL: 66.7%
   └─ studentss aprobados: 2/3

🏆 RENDIMIENTO POR ASIGNATURA:
  Mayor rendimiento:  Análisis Estadístico (8.00)
  Menor rendimiento:  Arquitecturas en la Nube (3.33)

Gráfico guardado en: reporte_promedios.png
```

---

## 🎨 Criterios de Evaluación Implementados

### ✅ Funcionalidad
- [x] Ejecución correcta sin errores
- [x] Cumplimiento de todos los requisitos
- [x] Lectura y procesamiento de CSV
- [x] Cálculos precisos de promedios y estadísticas

### ✅ Diseño Orientado a Objetos
- [x] Uso apropiado de clases (`Student`, `Subject`, `AcademicHistory`)
- [x] Encapsulamiento con atributos privados
- [x] Properties para acceso controlado
- [x] Métodos bien definidos (`calcular_promedio()`, `obtener_estado()`)
- [x] Documentación con docstrings

### ✅ Manejo de Datos
- [x] Lectura correcta de archivo CSV con pandas
- [x] Normalización de nombres de columnas
- [x] Validación y conversión de tipos
- [x] Manejo de valores especiales (espacios, NaN)

### ✅ Claridad del Código
- [x] Estructura lógica y modular
- [x] Comentarios descriptivos
- [x] Nombres de variables significativos
- [x] Separación de responsabilidades (helpers)

### ✅ Presentación de Resultados
- [x] Formatos claros y profesionales
- [x] Uso de símbolos visuales (✓, ✗, 📊, 🏆)
- [x] Reportes individuales detallados
- [x] Estadísticas comparativas
- [x] Gráfico de barras profesional con matplotlib

---

## 🔧 Personalización

### Cambiar Umbral de Aprobación

En `main.py`, línea 28:
```python
umbral_aprobacion = 6  # Cambiar al valor deseado
```

### Modificar Materias

En `FileHelper.py`, función `get_materias()`:
```python
return ['programacion', 'bases_de_datos', ...]  # Agregar/modificar
```

### Personalizar Gráfico

En `CalcHelper.py`, función `generar_grafico_promedios()`:
- Modificar colores, tamaños, estilos
- Cambiar resolución (parámetro `dpi`)
- Ajustar dimensiones de figura

---

## 👥 Autores

Proyecto desarrollado para la Maestría en Ciencia de Datos - UNAJ

---

## 📄 Licencia

Proyecto académico - UNAJ 2026
