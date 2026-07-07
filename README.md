# Analisis_de_Algoritmos_Tarea_2
# Guía de Ejecución

## 1. Librerías Necesarias a Instalar

Para instalar las dependencias requeridas para la ejecución de los algoritmos y la generación de gráficos, ejecuta el siguiente comando en la terminal:

```bash
pip install matplotlib
```

> **Nota:** Las librerías `csv`, `time`, `statistics` y `random` forman parte de la biblioteca estándar de Python y no requieren instalación.

---

## 2. Estructura del Proyecto

```
Analisis_de_Algoritmos_Tarea_2/
│
├── graph.py
├── bellman_ford.py
├── floyd.py
├── generator.py
├── experiments.py
├── resultados_experimento.py
├── datasets.py
├── tests.py
├── main.py
│
├── power-685-bus.mtx
├── bio-SC-TS.edges
│
└── README.md
```
## 3. Comandos para Ejecutar el Código

### 3.1 Verificación de Correctitud

Ejecuta los casos de prueba para comprobar que Bellman-Ford y Floyd-Warshall producen resultados correctos.

#### Windows (CMD o PowerShell)

```bash
python tests.py
```

#### Linux / macOS

```bash
python3 tests.py
```

#### Windows

```bash
python main.py
```

#### Linux / macOS

```bash
python3 main.py
```

### 3.2 Experimentos

Ejecuta los experimentos comparativos entre Bellman-Ford y Floyd-Warshall.

#### Windows

```bash
python experiments.py
```

#### Linux / macOS

```bash
python3 experiments.py
```

Se generarán los siguientes archivos:

```
results_sparse.csv
results_dense.csv
results_complete.csv
results_random.csv
```
Una vez finalizados los experimentos, ejecutar:

#### Windows

```bash
python resultados_experimento.py
```

#### Linux / macOS

```bash
python3 resultados_experimento.py
```

Se generarán automáticamente las figuras:

```
graph_sparse.png
graph_dense.png
graph_complete.png
graph_random.png
```

### 3.3 Ejecución sobre los Datasets Reales

Para procesar los datasets del Network Repository, los archivos

```
power-685-bus.mtx
bio-SC-TS.edges
```
ejecutar:

#### Windows

```bash
python datasets.py
```

#### Linux / macOS

```bash
python3 datasets.py
```
