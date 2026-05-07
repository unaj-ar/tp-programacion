
class Subject:
    def __init__(self, name, code):
        self.__name = name
        self.__code = code
    @property
    def name(self):
        return self.__name

    @property
    def code(self):
        return self.__code

def get_subjects_data():
    return {
        'programacion': 'Programación',
        'bases_de_datos': 'Bases de Datos',
        'analisis_estadistico': 'Análisis Estadístico',
        'arquitecturas_en_la_nube': 'Arquitecturas en la Nube',
        'aprendizaje_automatico': 'Aprendizaje Automático',
        'captura_de_informacion': 'Captura de Información'
    }

def get_subject():
    # Extraemos las llaves del diccionario de datos
    return list(get_subjects_data().keys())

def get_subject_name():
    # Retornamos el diccionario completo
    return get_subjects_data()