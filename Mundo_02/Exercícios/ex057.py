from random import choice

opcoes = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
computador = choice(opcoes)

print('''Sou seu computador...
Acabei de pensar em um número entre 0 e 10.
Será que você consegue adivinhar qual foi?''')

r = int(input('Qual o seu palpite? '))

while r != computador:
    print('Mais... Tente mais uma vez.')
    r = int(input('Qual o seu palpite? '))
print('Acertou!')
    





'''r = 's'

while r == 's':
    computador = choice(opcoes)
    print(computador)
    r = str(input('Deseja continuar [s/n]: '))
print('Fim')'''   