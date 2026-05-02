
class Student:
    def __init__(self, name, surname):
        self.__name = name
        self.__surname = surname
        self.__academicHistory = []

    @property
    def name(self):
        return self.__name

    # --- SETTER PARA EDAD (con validación) ---
    @property
    def surename(self):
        return self.__surname

