import os
os.system('cls || clear')

def tabuada_mult(numero):
    for i in range(11):
        print(f'{numero} x {i} = {numero * i}')

def tabuada_adicao(numero):
    for i in range(11):
        print(f'{numero} + {i} = {numero + i}')

def tabuada_sub(numero):
    for i in range(11):
        print(f'{numero} - {i} = {numero - i}')

def tabuada_divisao(numero):
    for i in range(11):
        print(f'{numero} / {i} = {numero / i}')

print('='*18)
print('TABUADA ZIKA')
print('='*18)

numero = int(input('Digite um número: '))

print('==== MOSTRANDO RESULTADOS ====')
tabuada_mult(numero)
tabuada_adicao(numero)
tabuada_divisao(numero)
tabuada_sub(numero)