# Valores padrão e field em dataclasses
# doc: https://docs.python.org/3/library/dataclasses.html
from dataclasses import dataclass, field


@dataclass
class Pessoa:
    #Valor padrão(IMÚTAVEL) pode ser escrito desta forma
    nome: str = field(
        default='MISSING', repr=False
    )

    #Ou também desta forma(IMÚTAVEL)
    sobrenome: str = 'Not sent'
    idade: int = 100

    #Caso seja valor padrão com tipo de dado MÚTAVEL, então é deste jeito
    enderecos: list[str] = field(default_factory=list)


if __name__ == '__main__':
    p1 = Pessoa()
    # print(fields(p1))
    print(p1.idade)