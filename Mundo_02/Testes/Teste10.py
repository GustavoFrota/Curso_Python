'''for c in range(1, 10):
    print(c)
print('Fim')'''

'''c = 1

while c < 10:
    print(c)
    c += 1
print('Fim')'''

'''n = 1

while n != 0:
    n = int(input('Digite um número: '))
print('Fim')'''

r = 'S'

while r == 'S':
    n1 = int(input('Digite o primeiro número: '))
    n2 = int(input('Digite o segundo número: '))
    soma = n1 + n2
    print(f'O resultado da soma é {soma}')
    r = str(input('Quer continuar? [S/N]: ')).upper()
print('Fim')