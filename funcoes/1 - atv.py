import os
os.system('cls || clear')

def logo_senai():
    os.system('cls || clear')
    print('='*15)
    print('  SENAI - BAHIA')
    print('='*15)

def mostrar_dados(nome, email, telefone):
    print(f'Nome: {nome}\nEmail: {email}\nTelefone: {telefone}')

logo_senai()
nome = input('Digite seu nome: ')

logo_senai()
email = input('Digite seu email: ')

logo_senai()
telefone = int(input('Digite seu número de telefone: '))


logo_senai()
mostrar_dados(nome, email, telefone)