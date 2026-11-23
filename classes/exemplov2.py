from dataclasses import dataclass
import os
os.system('cls || clear')

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str
    
    def mostrar_dados(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')
        print(f'E-mail: {self.email}')
        print('='*30)
    
    def email_marketing(self):
        print(f'Nome: {self.nome}')
        print(f'E-mail: {self.email}')
        print('='*30)
    
    def whatsapp_marketing(self):
        print(f'Nome: {self.nome}')
        print(f'Telefone: {self.telefone}')


lista_clientes = []

print('= SOLICITANDO DADOS =')
for i in range(2):
    dados = Cliente(
        nome = input('Digite seu nome: '),
        telefone = input('Digite seu número de contato: '),
        email = input('Digite seu e-mail: ')
    )
    lista_clientes.append(dados)

mostrar_dados(self)

