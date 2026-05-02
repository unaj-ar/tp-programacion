
class AcademicHistory:
    def __init__(self, year, subject, note):
        self.__year = year
        self.__subject = subject
        self.__note = note

    @property
    def name(self):
        return self.__name

    @property
    def code(self):
        return self.__code