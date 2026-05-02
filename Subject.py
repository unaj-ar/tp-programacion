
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