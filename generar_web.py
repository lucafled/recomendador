import pandas as pd
import numpy as np

# 1. LEER Y LIMPIAR LA INFORMACIÓN DE TU ENCUESTA
df = pd.read_csv('Musica_Encuesta_Completa.csv')

# Delimitar estrictamente a las columnas numéricas de canciones (índices 5 al 34)
canciones_cols = df.columns[5:35]

# Convertir a valores numéricos limpios
for col in canciones_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

# 2. DEFINIR EL ALGORITMO DEL SISTEMA DE RECOMENDACIÓN
def obtener_top5_recomendaciones(row, dataframe, cols):
    edad = row['¿Que edad tienes?']
    genero_fav = row['¿Que genero de musica es tu preferido?']
    
    # Filtrado colaborativo basado en el perfil de preferencia o rango de edad cercano
    grupo_similar = dataframe[
        (dataframe['¿Que genero de musica es tu preferido?'] == genero_fav) | 
        (dataframe['¿Que edad tienes?'].between(edad - 5, edad + 5))
    ]
    
    if len(grupo_similar) < 2:
        grupo_similar = dataframe
        
    # Calcular promedios, ordenar descendentemente y extraer las 5 mejores canciones
    promedios = grupo_similar[cols].mean().sort_values(ascending=False)
    return list(promedios.head(5).index)

# Procesar las recomendaciones personalizadas de las 29 personas
tabla_usuarios_html = ""
for idx, row in df.iterrows():
    top5 = obtener_top5_recomendaciones(row, df, canciones_cols)
    
    # Estructurar los datos demográficos individuales
    perfil_detallado = f"<strong>Edad:</strong> {row['¿Que edad tienes?']} años<br>" \
                       f"<strong>Género:</strong> {row['¿Con que genero te identificas?']}<br>" \
                       f"<strong>Ocupación:</strong> {row['¿Cual es tu ocupación?']}"
    
    # Formatear la lista numerada de canciones recomendadas
    lista_canciones = "<ol>" + "".join([f"<li>{cancion}</li>" for cancion in top5]) + "</ol>"
    
    # Añadir la fila a la tabla web
    tabla_usuarios_html += f"""
    <tr>
        <td><strong>Usuario #{idx + 1}</strong></td>
        <td>{perfil_detallado}</td>
        <td><span class="badge">{row['¿Que genero de musica es tu preferido?']}</span></td>
        <td>{lista_canciones}</td>
    </tr>
    """

# 3. ESTRUCTURAR LA PLANTILLA WEB COMPLETA (HTML5)
html_completo = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard: Sistema de Recomendación Musical</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>

    <header>
        <h1>🎵 Sistema de Recomendación de Música</h1>
        <p>Evidencia 2 — Procesamiento de Información de Usuarios y Análisis de Algoritmos</p>
    </header>

    <div class="container">
        
        <div class="card">
            <h2>1. Diseño Metodológico de la Encuesta</h2>
            <p>Este proyecto implementa una plataforma analítica basada en datos recolectados de una muestra poblacional de <strong>{df.shape[0]} participantes</strong>. La encuesta recopila variables esenciales de identidad y comportamiento para entrenar un modelo predictivo de preferencias musicales:</p>
            <ul>
                <li><strong>Mapeo Sociodemográfico:</strong> Edad cuantitativa, Ocupación y una variable de Género de enfoque incluyente.</li>
                <li><strong>Criterios Éticos:</strong> Implementación estricta de un <em>Aviso de Privacidad</em> transparente que garantiza el manejo confidencial y académico de las respuestas.</li>
                <li><strong>Matriz Evaluativa:</strong> Calificación directa de piezas sonoras en una escala limpia de 0 a 5 estrellas.</li>
            </ul>
        </div>

        <div class="card">
            <h2>2. Ingeniería y Limpieza de Datos</h2>
            <p>Para asegurar la estabilidad matemática del sistema, se utilizó la librería <code>pandas</code> ejecutando un ducto de limpieza automatizado:</p>
            <ol>
                <li><strong>Segmentación Matricial:</strong> Se separaron las columnas categóricas (como opiniones textuales secundarias) de la matriz de preferencias directas (columnas de la 5 a la 34).</li>
                <li><strong>Normalización Numérica:</strong> Forzado de tipos continuos mediante <code>pd.to_numeric()</code> para neutralizar errores de texto embebido.</li>
                <li><strong>Imputación de Vacíos:</strong> Reemplazo sistemático de valores ausentes (<code>NaN</code>) con el valor neutro <code>0</code>, impidiendo quiebres o sesgos numéricos en los promedios calculados.</li>
            </ol>
        </div>

        <div class="card">
            <h2>3. Arquitectura del Motor de Recomendación</h2>
            <p>El motor web funciona mediante un algoritmo de <strong>Filtrado Colaborativo basado en Usuarios (User-Based Filtering)</strong>. El sistema procesa los vectores individuales de la siguiente manera:</p>
            <pre>
# Lógica Matemática detrás del Website
Filtro_Grupo = Dataframe[(Gusto_Musical_Compartido) | (Rango_Edad_Cercano +/- 5 años)]
Vector_Promedios = Filtro_Grupo[Matriz_Musical].mean()
Top_5_Recomendaciones = Vector_Promedios.sort_values(ascending=False).head(5)
            </pre>
        </div>

        <div class="card">
            <h2>4. Dashboard de Resultados Dinámicos (29 Encuestados)</h2>
            <p>La siguiente tabla interactiva despliega el análisis automatizado y las <strong>5 canciones óptimas recomendadas</strong> por el sistema para el perfil de cada participante:</p>
            
            <div class="table-responsive">
                <table>
                    <thead>
                        <tr>
                            <th>Identificador</th>
                            <th>Perfil Sociodemográfico</th>
                            <th>Preferencia Principal</th>
                            <th>Top 5 Recomendaciones del Sistema</th>
                        </tr>
                    </thead>
                    <tbody>
                        {tabla_usuarios_html}
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <footer>
        <p>Análisis de Datos y Cultura Musical • Desarrollado con Python, Pandas y CSS Cordon</p>
    </footer>

</body>
</html>
"""

# 4. GUARDAR EL ARCHIVO INDEX.HTML FINAL
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_completo)

print("🚀 ¡Felicidades! Tu archivo web 'index.html' ha sido autogenerado con éxito.")
print("Abre el archivo 'index.html' en tu navegador para ver tu sitio web interactivo.")