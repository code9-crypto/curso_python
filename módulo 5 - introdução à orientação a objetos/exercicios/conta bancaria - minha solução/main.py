from conta_corrente import ContaCorrente
from conta_poupanca import ContaPoupanca
from cliente import Cliente
from banco import Banco


##########################EXECUTANDO APLICAÇÃO##############################

#Instanciando as contas
contaCorrente = ContaCorrente("0531", "123456789", 5000, 500)
print(f"Conta Corrente: {contaCorrente}")

contaPoupança = ContaPoupanca("0786", "012345678", 3000)
print(f"Conta poupança: {contaPoupança}")

#Instanciando os clientes
cliente1 = Cliente()
cliente1.nome = "William"
cliente1.idade = 34
cliente1.incluir_conta(contaCorrente)
print(cliente1)

cliente2 = Cliente()
cliente2.nome = "Ester"
cliente2.idade = 26
cliente2.incluir_conta(contaPoupança)
print(cliente2)


#Instanciando Banco
banco1 = Banco("Santander")
banco1.incluir_cliente(cliente1)
print(banco1)