#Traer un registro de N ventas para analizar con pandas
#Primeros pasos con pandas

from data.listasSimuladas import generar_ventas
from notebook.graficarBarras import generarBarra
from notebook.generarReportes import crearTabla
import pandas as pd
import matplotlib.pyplot as plt

datos_simulados=generar_ventas(1000)

#Organizando la fuente de datos con pandas
tablaOrdenada=pd.DataFrame(datos_simulados)

#1. Obtener la informacion general de la fuente de datos
#print(tablaOrdenada.info())

#2. Obtener la informacion estadistica basica (descriptiva) de la fuente de datos
#print(tablaOrdenada.describe())

#3. Obtener la informacion de los primeros N registros de la fuente de datos
#print(tablaOrdenada.head(20))

#4. Obtener la informacion de los ultimos N registros de la fuente de datos
#print(tablaOrdenada.tail(20))

#5. Acceder a una columna (Seleccionar) en especifico
#print(tablaOrdenada["vendedor"])

#6. TAREA como hago para acceder a varias columnas al mismo tiempo

#7. PUEDO APLICAR AGRUPACIONES (AGRUPAR DATOS NUMERICOS Y STRING)
#print(tablaOrdenada.groupby("producto")["total"].sum())
#print(tablaOrdenada.groupby("vendedor")["total"].sum())
#print(tablaOrdenada.groupby("fecha")["total"].sum().head(31))


##################################################################################
#TRANSFORMANDO DATOS CON PANDAS 
#APLICANDO FILTROS O DATA QUERIES

#PROFE
#Yo puedo obtener de los datos las ventas realizadas en enero de 2025?
queryUno=tablaOrdenada.query("fecha >= '2025-01-01' and fecha <= '2025-01-31' ")
crearTabla(queryUno,"reportes/tablaUno.html","Ventas de enero",200)

#Yo como adminsitrador del PV puedo ver la cantidad mayor o iguales 3?
queryDos=tablaOrdenada.query("cantidad >= 3")
#Yo como administrador del PV puedo ver cuales fueron las ventas del producto JEAN AJUSTADO
queryTres=tablaOrdenada.query("producto == 'Jean ajustado' ")
#Yo puedo puedo obtener las ventas de tallas M O L
tallasFiltradas=['M','L']
queryCuatro=tablaOrdenada.query("talla.isin(@tallasFiltradas)")
#Yo como lider de bodega puedo acceder a los productos cuyo preciounitario  entre los 150k y 300k
queryCinco=tablaOrdenada.query("precioUnitario >=150000 and precioUnitario<= 300000")
#Yo puedo ver las ventas que hizo Juan Jose Gallego
querySeis=tablaOrdenada.query("vendedor == 'Juan Jose Gallego' ")
#Yo puedo obtener las ventas de los fines de semana
#Cree una columna con el numero del dia de la semana Lunes=0, Domingo=6
tablaOrdenada["fecha"]=pd.to_datetime(tablaOrdenada["fecha"])
tablaOrdenada["dia_semana"]=tablaOrdenada["fecha"].dt.day_of_week
querySiete=tablaOrdenada.query("dia_semana == 5 or dia_semana == 6")
#Yo puedo ver ventas cuyo total sea mayor a 1Millon
queryOcho=tablaOrdenada.query("total > 1000000 ")
#Yo quiero ver todas las ventas de todos los prductos excluyendo las faldas
queryNueve=tablaOrdenada.query("producto!='Falda'")
#yo puedo ver las ventas entre dos fechas especificas
queryDiez=tablaOrdenada.query("fecha >= '2025-01-01' and fecha <= '2025-01-31' ")
#Implementación de los filtros propuestos

#1. Ventas con cantidad >3 y total >600K
queryOnce = tablaOrdenada.query("cantidad > 3 and total > 600000")

#2. Ventas de productos que contengan la palabra camisa
queryDoce = tablaOrdenada[tablaOrdenada['producto'].str.contains('Camisa', case=False)]

#3. Ventas de vendedores cuyo nombre contiene la palabra Juan
queryTrece = tablaOrdenada[tablaOrdenada['vendedor'].str.contains('Juan', case=False)]

#4. Ventas con precio unitario mayor al promedio general
promedio_precio = tablaOrdenada['precioUnitario'].mean()
queryCatorce = tablaOrdenada.query("precioUnitario > @promedio_precio")

#5. Ventas con total mayor al doble del precio unitario
queryQuince = tablaOrdenada.query("total > (precioUnitario * 2)")

#6. Ventas de tallas numéricas
queryDieciseis = tablaOrdenada[tablaOrdenada['talla'].str.match(r'^\d+$')]

#7. Ventas de pantalón o jean ajustado con cantidad >= 2
productos_filtro = ['Pantalón', 'Jean ajustado']
queryDiecisiete = tablaOrdenada.query("producto.isin(@productos_filtro) and cantidad >= 2")

#8. Ventas >400K y talla no numérica
queryDieciocho = tablaOrdenada.query("total > 400000")[~tablaOrdenada['talla'].str.match(r'^\d+$')]

#9. Ventas de todos menos las de Raul
queryDiecinueve = tablaOrdenada.query("vendedor != 'Raul Cossio'")

#10. Ventas ordenadas por total descendente (Bonus)
ventasOrdenadas = tablaOrdenada.sort_values('total', ascending=False)


#GRAFICAS A GENERAR
#total de ventas por producto
generarBarra(tablaOrdenada,"producto","total","Ventas totales por producto", 
            guardar_en="graficas/ventas_por_producto.png")

#total de ventas con cantidad >=3
filtroUno=tablaOrdenada.query("cantidad >= 3")
generarBarra(filtroUno,"producto","total","Ventas > 3 productos",
            guardar_en="graficas/ventas_cantidad_mayor_3.png")

#total de ventas por vendedor
generarBarra(tablaOrdenada,"vendedor","total","Desempeño de vendedores en la tienda san diego",
            guardar_en="graficas/desempeno_vendedores.png")

#Implementación de gráficas propuestas

#1. Total de ventas de productos caros (>300k)
filtroProductosCaros = tablaOrdenada.query("precioUnitario > 300000")
generarBarra(filtroProductosCaros, "producto", "total", "Ventas de productos premium (>300k)")

#2. Ventas de enero
filtroEnero = tablaOrdenada.query("fecha >= '2025-01-01' and fecha <= '2025-01-31'")
generarBarra(filtroEnero, "producto", "total", "Ventas por producto - Enero 2025")

#3. Ventas de jeans ajustados por vendedor
filtroJeans = tablaOrdenada.query("producto == 'Jean ajustado'")
generarBarra(filtroJeans, "vendedor", "total", "Ventas de Jean ajustado por vendedor")

#4. Unidades vendidas de talla XL
filtroXL = tablaOrdenada.query("talla == 'XL'")
generarBarra(filtroXL, "producto", "cantidad", "Unidades vendidas talla XL por producto")

#5. Gráfica propuesta: Promedio de venta por vendedor
agrupacionVendedor = tablaOrdenada.groupby("vendedor")["total"].mean()
plt.figure(figsize=(10,5))
plt.bar(agrupacionVendedor.index, agrupacionVendedor.values, color=["#8258C7","#58C783","#80C758","#C7C758","#C7585A"])
plt.title("Promedio de venta por vendedor")
plt.xlabel("Vendedor")
plt.ylabel("Promedio de venta")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()