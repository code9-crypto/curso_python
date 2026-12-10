class Pessoa:
    def __init__(self):
        self._nome = None
        self._idade = None

    #GETTERS AND SETTERS -> NOME E IDADE
    
    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, nome):
        self._nome = nome

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, idade):
        self._idade = idade