# Módulo de Analítica de Tiendas Chevignon

Sistema de análisis de datos para tiendas Chevignon que permite generar reportes y visualizaciones de ventas.

## Características

- Generación de datos simulados de ventas
- Análisis de ventas por producto, vendedor y fecha
- Generación de reportes en HTML
- Visualizaciones con gráficos de barras
- Múltiples filtros para análisis detallado

## Requisitos

- Python 3.x
- pip (gestor de paquetes de Python)

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/Brey012/TiendaPython.git
cd TiendaPython
```

2. Crear un entorno virtual:
```bash
python -m venv .venv
```

3. Activar el entorno virtual:
- En Windows (PowerShell):
```bash
.venv\Scripts\Activate.ps1
```
- En Windows (CMD):
```bash
.venv\Scripts\activate.bat
```
- En Linux/MacOS:
```bash
source .venv/bin/activate
```

4. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Estructura del Proyecto

- `data/`: Módulos para generación de datos
- `notebook/`: Funciones para reportes y gráficas
- `reportes/`: Almacena reportes generados
- `graficas/`: Almacena gráficas generadas
- `main.py`: Archivo principal con análisis
- `requirements.txt`: Dependencias del proyecto

## Uso

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Ejecutar el análisis:
   ```bash
   python main.py
   ```

## Filtros Disponibles

- Ventas por fecha
- Ventas por producto
- Ventas por vendedor
- Análisis por talla
- Análisis por precio
- Y más...

Los reportes se guardan en la carpeta `reportes/` y las gráficas en `graficas/`.