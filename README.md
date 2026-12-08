# Visualización de sismos significativos (1965–2016) con Tableau y Power BI

**Dataset:** [USGS Significant Earthquakes 1965-2016](https://www.kaggle.com/datasets/usgs/earthquake-database) (Kaggle), 23,412 sismos de magnitud 5.5 o mayor.
**Herramientas:** Tableau Public y Power BI Desktop (gratuitas).

## Contenido

| # | Herramienta | Tipo | Visualizaciones |
|---|---|---|---|
| 1 | Tableau | 2D | Mapa de puntos + mapa de calor |
| 2 | Tableau | 2D | Mapa coroplético + barras |
| 3 | Tableau | 2D | Mapa de árbol |
| 4 | Power BI | 2D | Línea + velas |
| 5 | Power BI | 2D | Coordenadas paralelas + radial |
| 6 | Power BI | 2D | Tarta multinivel + red |
| 7 | Tableau | 3D | Globo 3D (mapa de puntos) |
| 8 | Tableau | 3D | Dispersión 3D |
| 9 | Power BI | 3D | Columnas 3D sobre mapa |
| 10 | Power BI | 3D | Barras 3D |

## Instrucciones

**Objetivo:** realizar 10 prácticas de visualización de datos con el dataset de sismos significativos: 6 en 2D (3 en Tableau y 3 en Power BI) y 4 en 3D (2 en Tableau y 2 en Power BI). Cada práctica usa tipos de visualización distintos y varias incluyen mapas.

**Antes de empezar**
1. Instala las herramientas gratuitas: **Tableau Public** y **Power BI Desktop** (Windows).
2. Para las prácticas 6 y 10 instala **Python 3** y las librerías con `pip install pandas numpy matplotlib networkx`, y en Power BI indica la carpeta de Python (Archivo > Opciones > Scripting de Python).
3. Para las prácticas 4 y 5 instala el visual gratuito **Deneb** desde Power BI (Más objetos visuales).
4. La práctica 9 usa el visual **Azure Maps** de Power BI y requiere conexión a internet.
5. Descarga los archivos del repositorio: `data/sismos.csv` (todas las prácticas), `data/sismos_3D.csv` (prácticas 7 y 8), la carpeta `python/` (prácticas 6 y 10) y la carpeta `deneb/` (prácticas 4 y 5).

**Cómo trabajar cada práctica**
1. Lee el **Planteamiento**: es la pregunta que debe responder tu visualización.
2. Sigue el **Desarrollo** paso a paso, en la herramienta que indica el título de la práctica.
3. Si quieres, hazle la misma pregunta a un chatbot de IA gratuito (Gemini, ChatGPT, Claude o Copilot) con el archivo de datos y compara su respuesta con lo que ves en tu visualización.
4. Toma una captura de tu resultado y guárdala en la carpeta `capturas/` con el nombre que aparece en **Evidencia**.
5. Escribe con tus palabras qué responde tu visualización al planteamiento (tu resultado).

**Qué debes entregar**
- Las 10 visualizaciones terminadas, con su captura en `capturas/`.
- Tu respuesta a cada planteamiento.
- El repositorio de GitHub con los archivos de datos, el código de Python y los archivos de Deneb que usaste.

---

## Práctica 1: Mapa de puntos y mapa de calor (Tableau, 2D)

**Planteamiento:** ¿Qué zonas del mundo concentran los sismos más fuertes?

**Desarrollo**
1. Se conectó `sismos.csv` (Datos > Archivo de texto).
2. **Mapa de puntos:** `Longitude` en Columnas, `Latitude` en Filas, `ID` en Detalle, `Depth km` en Color (profundidad). Mapa oscuro (Mapa > Capas de mapa) con Lavado 0%.
3. **Mapa de calor:** se crearon los campos calculados `HexX = HEXBINX([Longitude]/3,[Latitude]/3)*3` y `HexY = HEXBINY([Longitude]/3,[Latitude]/3)*3`, con rol geográfico Longitud/Latitud, y se convirtieron en dimensión.
4. `HexX` en Columnas, `HexY` en Filas, `Recuento de ID` en Color.
5. Tipo de marca **Densidad**, paleta naranja-rojo, y en Editar colores > Avanzado se fijó Fin = 100.

**Evidencia:** `capturas/p01_mapa_de_puntos.png`, `capturas/p01_mapa_de_calor.png`

---

## Práctica 2: Mapa coroplético y barras (Tableau, 2D)

**Planteamiento:** ¿Qué 10 países tienen más sismos y cuáles tienen más sismos mayores a 7?

**Desarrollo**
1. Hoja nueva: `Country` con rol geográfico País/Región, tipo de marca **Mapa relleno**, `Recuento de ID` en Color con paleta roja.
2. Hoja de barras: `Country` en Filas, `Recuento de ID` en Columnas, ordenado de mayor a menor.
3. Filtro de `Country`: Superior 10 por Recuento de ID. `Mag_Class` en Color.
4. Dashboard con ambos gráficos y el mapa configurado como filtro (Usar como filtro). Se ajustó el tamaño y se quitó la Antártida.

**Evidencia:** `capturas/p02_mapa_coropletico_y_barras.png`

---

## Práctica 3: Mapa de árbol (Tableau, 2D)

**Planteamiento:** ¿Cómo se reparten los sismos por país y cuál tiene los sismos más profundos?

**Desarrollo**
1. Hoja nueva con tipo de marca **Mapa de árbol**. `Country` en Etiqueta.
2. Se quitó `Region` para que cada país fuera un solo rectángulo (de 712 a 12 marcas).
3. Filtro de `Country`: Superior 12 por Recuento de ID.
4. `Recuento de ID` en Tamaño y en Etiqueta, `Promedio de Depth km` en Color.
5. Títulos: leyenda "Profundidad promedio (km)".

**Evidencia:** `capturas/p03_mapa_de_arbol.png`

---

## Práctica 4: Línea y velas (Power BI, 2D)

**Planteamiento:** ¿Aumentaron los sismos fuertes con los años o solo se miden mejor?

**Desarrollo**
1. Se conectó `sismos.csv` (Obtener datos > Texto/CSV) y se revisaron los tipos de datos.
2. **Línea:** gráfico de líneas con `Year` en el eje X y `Recuento de ID` en el eje Y.
3. **Velas:** se instaló el visual **Deneb** (Más objetos visuales), con lenguaje Vega-Lite y plantilla vacía.
4. Campos en Valores: `Year`, `Magnitude` e `ID` (sin resumir).
5. Se pegó la especificación `deneb/velas.json` y se pulsó ▷. La línea fina va del mínimo al máximo de cada año, la barra gruesa cubre del primer al tercer cuartil, y el color indica la magnitud máxima.

**Evidencia:** `capturas/p04_grafico_de_linea.png`, `capturas/p04_grafico_de_velas.png`

---

## Práctica 5: Coordenadas paralelas y radial (Power BI, 2D)

**Planteamiento:** En los sismos de magnitud 7 o más, ¿qué relación hay entre magnitud, profundidad y año? ¿Hay meses con más sismos?

**Desarrollo**
1. Los campos numéricos se configuraron en "No resumir".
2. **Paralelas:** visual Deneb (Vega-Lite) con `ID`, `Magnitude`, `Depth_km`, `Year`, `Latitude`, `Longitude` y `Depth_Class`. Filtro `Magnitude ≥ 7` (unos 740 sismos). Se pegó `deneb/paralelas.json`.
3. **Radial:** otro visual Deneb en página nueva con `ID`, `Month`, `Magnitude` y `Depth_Class`. Se pegó `deneb/radial.json` y se cambió `"zero": false` por `"zero": true` para no exagerar las diferencias.

**Evidencia:** `capturas/p05_coordenadas_paralelas.png`, `capturas/p05_grafico_radial.png`

---

## Práctica 6: Tarta multinivel y red (Power BI, 2D)

**Planteamiento:** ¿Qué países concentran los sismos mayores a 7?

**Desarrollo**
1. Se instaló Python y las librerías: `pip install pandas numpy matplotlib networkx`.
2. En Power BI: Archivo > Opciones > Scripting de Python, se indicó la carpeta de Python.
3. **Tarta multinivel:** visual **Py** con `ID`, `Depth_Class` y `Mag_Class`. Se pegó `python/powerbi_tarta_multinivel.py` y se pulsó ▶. Anillo interior = profundidad, anillo exterior = magnitud, con la leyenda a la derecha.
4. **Red:** otro visual **Py** con `ID`, `Country` y `Mag_Class`. Se pegó `python/powerbi_red.py` y se pulsó ▶. Los 12 países con más sismos van a la izquierda y las 4 clases de magnitud a la derecha; el grosor de la línea es la cantidad de sismos.

**Evidencia:** `capturas/p06_tarta_multinivel.png`, `capturas/p06_diagrama_de_red.png`

---

## Práctica 7: Globo 3D (Tableau, 3D)

**Planteamiento:** ¿Cómo se ve el Anillo de Fuego y a qué profundidad ocurren los sismos?

**Desarrollo**
1. Parámetros (flotante, tipo rango): `Centro Lon` (-180 a 180) y `Centro Lat` (-90 a 90).
2. Se conectó `sismos_3D.csv` como segunda fuente de datos (sismos, costas y cuadrícula).
3. Campos calculados:
```
GX = (6371-MAX([Depth_km],0))*COS(RADIANS([Latitude]))*SIN(RADIANS([Longitude]-[Centro Lon]))

GY = (6371-MAX([Depth_km],0))*(COS(RADIANS([Centro Lat]))*SIN(RADIANS([Latitude]))-SIN(RADIANS([Centro Lat]))*COS(RADIANS([Latitude]))*COS(RADIANS([Longitude]-[Centro Lon])))

Visible = SIN(RADIANS([Centro Lat]))*SIN(RADIANS([Latitude]))+COS(RADIANS([Centro Lat]))*COS(RADIANS([Latitude]))*COS(RADIANS([Longitude]-[Centro Lon]))>=0
```
4. `GX` en Columnas, `GY` en Filas, `ID` en Detalle, `Visible` en Filtros (Verdadero), `Capa Color` en Color, `Tam` en Tamaño, marca Círculo.
5. Colores: costa gris/celeste, cuadrícula gris oscuro, superficial amarillo, intermedio naranja, profundo rojo.
6. Formato: fondo negro, ejes fijos de -6500 a 6500, sin encabezados ni cuadrícula.
7. Se muestran los controles de `Centro Lon` y `Centro Lat`. Vistas: Lon 150 / Lat 10 (Pacífico) y Lon -100 (América).

**Evidencia:** `capturas/p07_globo_3d_pacifico.png`, `capturas/p07_globo_3d_america.png`

---

## Práctica 8: Dispersión 3D (Tableau, 3D)

**Planteamiento:** ¿Cómo se distribuyen longitud, latitud y profundidad a la vez?

**Desarrollo**
1. Parámetros (flotante, rango): `Giro` (0 a 360, paso 10) y `Altura` (0 a 90, paso 5).
2. En la fuente `sismos_3D`: `Depth_neg = -MAX([Depth_km],0)`.
3. Campos calculados:
```
X3D = ([Longitude]/180)*COS(RADIANS([Giro]))-([Latitude]/90)*SIN(RADIANS([Giro]))

Y3D = ([Depth_neg]/700)*COS(RADIANS([Altura]))+(([Longitude]/180)*SIN(RADIANS([Giro]))+([Latitude]/90)*COS(RADIANS([Giro])))*SIN(RADIANS([Altura]))
```
4. `X3D` en Columnas, `Y3D` en Filas, `ID` en Detalle, `Capa Color` en Color, `Tam` en Tamaño, marca Círculo.
5. Paleta: costa celeste `#4FC3F7`, cuadrícula gris azulado, superficial amarillo, intermedio naranja, profundo rojo `#FF1744`.
6. Fondo negro, sin ejes ni cuadrícula, controles de `Giro` y `Altura` visibles.
7. Vistas: Altura 90 (desde arriba, se ven los bordes de placa) y Altura 30 con Giro 30, 120 y 210.

**Evidencia:** `capturas/p08_dispersion_3d_vista_superior.png`, `capturas/p08_dispersion_3d_inclinada.png`

---

## Práctica 9: Columnas 3D sobre mapa (Power BI, 3D)

**Planteamiento:** ¿En qué zonas del mundo se acumulan más sismos y por qué?

**Desarrollo**
1. Se crearon dos columnas calculadas (DAX) para agrupar en cuadros de 2° × 2°:
```
Lat_Grid = ROUND(sismos[Latitude]/2,0)*2
Lon_Grid = ROUND(sismos[Longitude]/2,0)*2
```
2. En Herramientas de columna: categoría de datos Latitud/Longitud y resumen "No resumir".
3. Se insertó el visual **Azure Maps**: `Lat_Grid` en Latitud, `Lon_Grid` en Longitud, `ID` en Tamaño (Recuento de ID).
4. En Formato visual: se apagó la capa de burbujas y se encendió la **capa de columnas 3D**.
5. Ajustes: forma Cilindro, alto máximo 150 px, ancho 2 px, relleno naranja `#FF9100` con transparencia 20%.
6. Estilo de mapa Night, mapa inclinado, título "Concentración de sismos por cuadro de 2° × 2°".

**Evidencia:** `capturas/p09_columnas_3d_mundo.png`, `capturas/p09_columnas_3d_america.png`

---

## Práctica 10: Barras 3D (Power BI, 3D)

**Planteamiento:** ¿Cómo cambia el número de sismos por década y por clase de magnitud?

**Desarrollo**
1. Visual **Py** (Python) con `ID`, `Decade` y `Mag_Class`.
2. Se pegó `python/powerbi_barras3d.py` y se pulsó ▶.
3. Se cambió el ángulo de vista a `ax.view_init(elev=28, azim=-140)` para que las barras altas no tapen a las demás.
4. Título: "Sismos por década y clase de magnitud (barras 3D)".

**Evidencia:** `capturas/p10_barras_3d.png`
