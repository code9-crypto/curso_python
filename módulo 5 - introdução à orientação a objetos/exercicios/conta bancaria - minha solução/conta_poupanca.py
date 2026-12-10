from contas import Conta

#Classe conta poupança que herda de conta
class ContaPoupanca(Conta):
    def __init__(self, agencia, conta, saldo):
        super().__init__(agencia, conta, saldo)#Aqui está levando as atribuições da instancia para a super classe

    def _sacar(self, valor) -> float:
        self.saldo -= valor
        return self.saldo

    #Este método será para representar esta classe conta poupança
    def __repr__(self):
        return f"Agencia: {self.agencia!r}, Conta: {self.conta!r}, Saldo: {self.saldo!r}"
