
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

def get_subject():
    return ['programacion', 'bases_de_datos', 'analisis_estadistico',
            'arquitecturas_en_la_nube', 'aprendizaje_automatico', 'captura_de_informacion']


def get_subject_name():
    return {
        'programacion': 'Programación',
        'bases_de_datos': 'Bases de Datos',
        'analisis_estadistico': 'Análisis Estadístico',
        'arquitecturas_en_la_nube': 'Arquitecturas en la Nube',
        'aprendizaje_automatico': 'Aprendizaje Automático',
        'captura_de_informacion': 'Captura de Información'
    }