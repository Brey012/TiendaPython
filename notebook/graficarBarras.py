import matplotlib.pyplot as plt
import os

def generarBarra(tablaOrdenada, columnaX, columnaY, titulo, guardar_en=None):
    """
    Genera una gráfica de barras y opcionalmente la guarda en un archivo.
    
    Parámetros:
    - tablaOrdenada: DataFrame de pandas con los datos
    - columnaX: Nombre de la columna para el eje X
    - columnaY: Nombre de la columna para el eje Y
    - titulo: Título de la gráfica
    - guardar_en: Ruta donde guardar la gráfica (opcional). Ejemplo: 'graficas/ventas.png'
    """
    colores=[
        "#8258C7",
        "#58C783",
        "#80C758",
        "#C7C758",
        "#C7585A"
    ]

    agrupacionDatos=tablaOrdenada.groupby(columnaX)[columnaY].sum()
    
    if agrupacionDatos.empty:
        print(f"Advertencia: No hay datos para graficar con el filtro aplicado para '{titulo}'")
        return
        
    plt.figure(figsize=(10,5))
    plt.bar(agrupacionDatos.index,agrupacionDatos.values,color=colores)
    plt.title(titulo)
    plt.xlabel(columnaX)
    plt.ylabel(columnaY)
    
    # Si hay etiquetas largas en el eje X, las rotamos para mejor legibilidad
    if max([len(str(x)) for x in agrupacionDatos.index]) > 10:
        plt.xticks(rotation=45)
    
    plt.tight_layout()  # Ajusta automáticamente los márgenes
    
    # Si se especifica una ruta para guardar
    if guardar_en:
        # Crear el directorio si no existe
        directorio = os.path.dirname(guardar_en)
        if directorio:
            os.makedirs(directorio, exist_ok=True)
        
        # Guardar la gráfica
        plt.savefig(guardar_en, dpi=300, bbox_inches='tight')
        print(f"Gráfica guardada en: {guardar_en}")
    
    plt.show()