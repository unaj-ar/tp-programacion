
class AcademicHistory:

    def __init__(self, year, subject, note):
        self.__year = year
        self.__subject = subject
        self.__note = note

    @property
    def year(self):
        return self.__year

    @property
    def subject(self):
        return self.__subject
    
    @property
    def note(self):
        return self.__note
