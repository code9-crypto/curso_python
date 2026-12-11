# namedtuples - tuplas imutáveis com nomes para valores
# Usamos namedtuples para criar classes de objetos que são apenas um
# agrupamento de atributos, como classes normais sem métodos, ou registros de
# bases de dados, etc.
# As namedtuples são imutáveis assim como as tuplas.
# https://docs.python.org/3/library/collections.html#collections.namedtuple
# https://docs.python.org/3/library/typing.html#typing.NamedTuple
# https://brasilescola.uol.com.br/curiosidades/baralho.htm
# from collections import namedtuple
from typing import NamedTuple

"""Namedtuples

Usadas para registros de dados, os quais esses não serão alterados no decorrer
do programa. Normalmente usadas para configurações de banco de dados
"""

#há esta forma de criar uma namedtuple( a qual achei melhor )
class Carta(NamedTuple):
    valor: str = 'VALOR'
    naipe: str = 'NAIPE'


#Mas também existe esssa(vai da preferência da pessoa)
# Carta = namedtuple(
#     'Carta', ['valor', 'naipe'],
#     defaults=['VALOR', 'NAIPE']
# )
as_espadas = Carta('A')

if __name__ == "__main__":
    print(as_espadas._asdict())
    print(as_espadas)
    print(as_espadas[0])
    print(as_espadas.valor)
    print(as_espadas[1])
    print(as_espadas.naipe)

    print()
    print(as_espadas._fields)#exibe as chaves como uma tupla
    print(as_espadas._field_defaults)#exibe chave e valor como um dicionario


    for valor in as_espadas:
        print(valor)