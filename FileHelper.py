import pandas as pd

def ejemplo_lectura_csv(ruta):
    # Leer el archivo CSV
    df = pd.read_csv(ruta)
    # Mostrar las primeras filas para verificar
    print(df.head())
    # El valor en la fila 0, columna 'programacion'
    primera_nota = df.loc[0, 'programacion']
    print(f"Primera nota de programación: primera_nota}")
    return df