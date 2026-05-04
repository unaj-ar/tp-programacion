
from FileHelper import read_csv
from Student import Student
from Subject import get_subject
from CalcHelper import (promedio_por_asignatura, porcentaje_aprobacion_general,
                        generate_average_graph, imprimir_estadisticas_generales)


def main():
    """
    1. Read CSV
    2. Create students
    3. Cals estadísticas
    4. Reports & graph
    """
    
    archivo_csv = "data.csv"
    umbral_aprobacion = 6 
    
    print("\n" + "="*70)
    print(" " * 10 + "SISTEMA DE ANÁLISIS ACADÉMICO")
    print(" " * 8 + "Maestría en Ciencia de Datos - UNAJ")
    print("="*70)

    print("Step 1. Read Csv \n")
    try:
        df = read_csv(archivo_csv)
        print(f"Archivo cargado exitosamente: {len(df)} estudiantes encontrados")
    except FileNotFoundError:
        print(f"✗ Error: No se encontró el archivo '{archivo_csv}'")
        return
    except Exception as e:
        print(f"✗ Error al leer el archivo: {e}")
        return

    materias = get_subject()
    lista_students = []

    print("Step 2. Create students \n")
    for idx, fila in df.iterrows():
        califications = {materia: int(fila[materia]) for materia in materias if materia in fila}
        
        students = Student(
            name=fila['nombre'],
            surname=fila['apellido'],
            grades=califications
        )
        lista_students.append(students)

    print("Step 3. Calc...")
    
    promedios = promedio_por_asignatura(df, materias)
    
    porcentaje_aprob = porcentaje_aprobacion_general(lista_students, umbral_aprobacion)

    print("Step 4. Show results \n")

    print(" "*22 + "REPORTES INDIVIDUALES" + " "*25 )

    for students in lista_students:
        print(students)
    
    imprimir_estadisticas_generales(promedios, porcentaje_aprob, lista_students)
    generate_average_graph(promedios, 'reporte_promedios.png')
    


if __name__ == "__main__":
    main()
