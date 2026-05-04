
class Student:    
    def __init__(self, name, surname, grades=None):
        self.__name = name
        self.__surname = surname
        self.__grades = grades if grades is not None else {}

    @property
    def name(self):
        return self.__name

    @property
    def surname(self):
        return self.__surname
    
    @property
    def grades(self):
        return self.__grades
    
    def calc_average(self):
        if not self.__grades:
            return 0.0
        
        notas_validas = [nota for nota in self.__grades.values() if nota > 0]
        
        if not notas_validas:
            return 0.0
            
        return sum(notas_validas) / len(notas_validas)
    
    def get_status(self, umbral=6):
        average = self.calc_average()
        return "Aprobado" if average >= umbral else "Reprobado"
    
    def status_by_subject(self, umbral=6):
        return {materia: nota >= umbral for materia, nota in self.__grades.items()}
    
    def __str__(self):
        average = self.calc_average()
        status = self.get_status()
        
        result = f"\n{'='*60}\n"
        result += f"students: {self.__name} {self.__surname}\n"
        result += f"{'-'*60}\n"
        result += "Calificaciones por materia:\n"
        
        nombres_materias = {
            'programacion': 'Programación',
            'bases_de_datos': 'Bases de Datos',
            'analisis_estadistico': 'Análisis Estadístico',
            'arquitecturas_en_la_nube': 'Arquitecturas en la Nube',
            'aprendizaje_automatico': 'Aprendizaje Automático',
            'captura_de_informacion': 'Captura de Información'
        }
        
        for materia, nota in self.__grades.items():
            nombre_legible = nombres_materias.get(materia, materia)
            estado_materia = "✓" if nota >= 6 else "✗"
            result += f"  {estado_materia} {nombre_legible:30s}: {nota:2d}\n"
        
        result += f"{'-'*60}\n"
        result += f"Promedio General: {average:.2f}\n"
        result += f"Estado Académico: {status}\n"
        result += f"{'='*60}\n"
        
        return result
