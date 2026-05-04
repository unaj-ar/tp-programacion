import matplotlib.pyplot as plt

from Subject import get_subject_name


def promedio_por_asignatura(df, subjects):
    averages = {}
    for materia in subjects:
        if materia in df.columns:
            # Filtrar valores mayores a 0 para calcular promedio
            notas_validas = df[materia][df[materia] > 0]
            if len(notas_validas) > 0:
                averages[materia] = notas_validas.mean()
            else:
                averages[materia] = 0.0
    return averages


def porcentaje_aprobacion_general(students, umbral=6):
    if not students:
        return 0.0
    
    approved = sum(1 for est in students if est.calc_average() >= umbral)
    return (approved / len(students)) * 100


def materia_mejor_y_peor(averages_dict):

    if not averages_dict:
        return None, 0, None, 0
    
    materia_mejor = max(averages_dict, key=averages_dict.get)
    materia_peor = min(averages_dict, key=averages_dict.get)
    
    return materia_mejor, averages_dict[materia_mejor], materia_peor, averages_dict[materia_peor]


def generate_average_graph(averages_dict, archivo_salida='reporte_averages.png'):

    nombres_subjects = {
        'programacion': 'Programación',
        'bases_de_datos': 'Bases de Datos',
        'analisis_estadistico': 'Análisis\nEstadístico',
        'arquitecturas_en_la_nube': 'Arquitecturas\nen la Nube',
        'aprendizaje_automatico': 'Aprendizaje\nAutomático',
        'captura_de_informacion': 'Captura de\nInformación'
    }
    
    # Preparar datos para el gráfico
    subjects = list(averages_dict.keys())
    averages = list(averages_dict.values())
    nombres_legibles = [nombres_subjects.get(m, m) for m in subjects]
    
    # Crear figura y eje
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Crear colores: verde para >= 6, rojo para < 6
    colores = ['#2ecc71' if p >= 6 else '#e74c3c' for p in averages]
    
    # Crear gráfico de barras
    barras = ax.bar(range(len(subjects)), averages, color=colores, alpha=0.8, edgecolor='black')
    
    # Agregar línea de aprobación en 6
    ax.axhline(y=6, color='#3498db', linestyle='--', linewidth=2, label='Umbral de aprobación (6)')
    
    # Personalizar el gráfico
    ax.set_xlabel('Asignaturas', fontsize=12, fontweight='bold')
    ax.set_ylabel('Promedio de Calificaciones', fontsize=12, fontweight='bold')
    ax.set_title('Rendimiento Académico por Asignatura\nMaestría en Ciencia de Datos', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(range(len(subjects)))
    ax.set_xticklabels(nombres_legibles, rotation=0, ha='center', fontsize=9)
    ax.set_ylim(0, 10)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.legend(loc='upper right')
    
    # Agregar valores sobre las barras
    for i, (barra, promedio) in enumerate(zip(barras, averages)):
        altura = barra.get_height()
        ax.text(barra.get_x() + barra.get_width()/2., altura + 0.2,
                f'{promedio:.2f}',
                ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    # Ajustar diseño y guardar
    plt.tight_layout()
    plt.savefig(archivo_salida, dpi=300, bbox_inches='tight')
    print(f"\nGráfico guardado en: {archivo_salida}")
    
    # Mostrar el gráfico
    plt.show()


def imprimir_estadisticas_generales(average_dict, average_approved, students):

    name_subjects = get_subject_name()
    
    print("\n" + "="*70)
    print(" " * 15 + "ESTADÍSTICAS GENERALES DEL GRUPO")
    print("="*70)
    
    print(" Promedio por asignatura:")
    print("-" * 70)
    for subject_name, average in average_dict.items():
        name_show = name_subjects.get(subject_name, subject_name)
        status = "Aprobada" if average >= 6 else "✗ Reprobada"
        print(f"  {name_show:35s}: {average:5.2f}  [{status}]")
    
    print("\n" + "-" * 70)
    print(f" % DE APROBACIÓN GENERAL: {average_approved:.1f}%")
    approved = sum(1 for est in students if est.calc_average() >= 6)
    repproved = len(students) - approved
    print(f" estudiantes aprobados: {approved}/{len(students)}")
    print(f" estudiantes reprobados: {repproved}/{len(students)}")

    materia_mejor, prom_mejor, materia_peor, prom_peor = materia_mejor_y_peor(average_dict)
    
    print(" RENDIMIENTO POR ASIGNATURA:")
    print("-" * 70)
    print(f"  Mayor rendimiento:  {name_subjects.get(materia_mejor, materia_mejor):35s} ({prom_mejor:.2f})")
    print(f"  Menor rendimiento:  {name_subjects.get(materia_peor, materia_peor):35s} ({prom_peor:.2f})")
    
    print("\n" + "="*70)
