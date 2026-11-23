from dataclasses import dataclass
import os
os.system('cls || clear')

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str

lista_clientes = []

print('= SOLICITANDO DADOS =')
for i in range(2):
    dados = Cliente(
        nome = input('Digite seu nome: '),
        telefone = input('Digite seu número de contato: '),
        email = input('Digite seu e-mail: ')
    )
    lista_clientes.append(dados)

print('\n= EXIBINDO DADOS =')
for cliente in lista_clientes:
    print(f'Nome: {cliente.nome}')
    print(f'Telefone: {cliente.telefone}')
    print(f'E-mail: {cliente.email}')
    print('='*30)