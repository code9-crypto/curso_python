from pessoa import Pessoa

###############CLASSE SEPARADA -> BANCO#####################################
class Banco:
    def __init__(self, nome):
        self.nome = nome
        self._cliente = None
        #self._conta = None

    @property
    def cliente(self):
        return self._cliente

    @property
    def conta(self):
        return self._conta

    def autenticar(self): ...

    def incluir_cliente(self, cliente: Pessoa):
        self._cliente = cliente        

    def __repr__(self):
        return f"Banco: {self.nome}, Cliente -> {self.cliente}"
