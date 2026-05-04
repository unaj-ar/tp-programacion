import pandas as pd

from Subject import get_subject

def read_csv(ruta):
    df = pd.read_csv(ruta)

    df.columns = df.columns.str.strip()

    columnas_map = {
        'Nombre': 'nombre',
        'apellido': 'apellido',
        'programación': 'programacion',
        'bases_d_datos': 'bases_de_datos',
        'estadística': 'analisis_estadistico',
        'Arq_nube': 'arquitecturas_en_la_nube',
        'Ap_automático': 'aprendizaje_automatico',
        'cap_información': 'captura_de_informacion'
    }

    df.rename(columns=columnas_map, inplace=True)
    
    df = df.dropna(axis=1, how='all')
    
    materias = get_subject()

    for materia in materias:
        if materia in df.columns:
            df[materia] = pd.to_numeric(df[materia], errors='coerce')
            df[materia] = df[materia].fillna(0).astype(int)
    
    df['nombre'] = df['nombre'].str.strip()
    df['apellido'] = df['apellido'].str.strip()
    
    return df

