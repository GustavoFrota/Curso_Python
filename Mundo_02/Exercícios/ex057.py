from random import choice

opcoes = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
computador = choice(opcoes)

print('''Sou seu computador...
Acabei de pensar em um número entre 0 e 10.
Será que você consegue adivinhar qual foi?''')

r = int(input('Qual o seu palpite? '))
palpites = 0

while r != computador:
    if r < computador:
        print('Mais... Tente um número maior!')
    else:
        print('Menos... Tente um número menor!')

    palpites += 1

    r = int(input('Qual o seu palpite? '))
print(f'Acertou com {palpites} tentativas! Parabéns!')
    





'''r = 's'

while r == 's':
    computador = choice(opcoes)
    print(computador)
    r = str(input('Deseja continuar [s/n]: '))
print('Fim')'''   