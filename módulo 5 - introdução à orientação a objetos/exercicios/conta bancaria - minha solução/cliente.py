from contas import Conta
from pessoa import Pessoa

#Classe Cliente que herda de Pessoa
class Cliente(Pessoa):
    def __init__(self):
        self._conta = None

    #GETTER -> conta
    @property
    def conta(self):
        return self._conta

    def incluir_conta(self, conta: Conta):
        self._conta = conta

    def __repr__(self):
        return f"Nome: {self.nome}, Idade: {self.idade}, Conta -> {self.conta}"

