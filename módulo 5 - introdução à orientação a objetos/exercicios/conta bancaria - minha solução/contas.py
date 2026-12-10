from abc import ABC, abstractmethod

###############Classes Abstratas -> Conta e Pessoa######################
class Conta(ABC):
    def __init__(self, agencia: str, conta: str, saldo: float):
        self.agencia = agencia
        self.conta = conta
        self.saldo = saldo

    def _depositar(self, valor):
        self.saldo += valor

    @abstractmethod
    def _sacar(self, valor) -> float: ...
