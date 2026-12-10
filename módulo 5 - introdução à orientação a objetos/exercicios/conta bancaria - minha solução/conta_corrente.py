from contas import Conta

#Classe conta corrente que herda de Conta
class ContaCorrente(Conta):
    def __init__(self, agencia: str, conta: str, saldo: float, limite: float):
        super().__init__(agencia, conta, saldo) #Aqui está levando as atribuições da instancia para a super classe
        self.limite = limite

    def _sacar(self, valor) -> float: ...

    #Este método será para representar esta classe conta corrente
    def __repr__(self):
        return f"Agencia: {self.agencia!r}, Conta: {self.conta!r}, Saldo: {self.saldo!r}, Limite: {self.limite!r}"
    