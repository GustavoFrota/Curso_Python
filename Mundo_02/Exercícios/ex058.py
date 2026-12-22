from time import sleep

n1 = int(input('Primeiro valor: '))
n2 = int(input('Segundo valor: '))

r = 0

while r != 5:
    sleep(2)
    print('''
            [ 1 ] somar
            [ 2 ] multiplicar
            [ 3 ] maior
            [ 4 ] novos números
            [ 5 ] sair do programa
            ''')
    r = int(input('Qual a sua opção? '))

    if r == 1:
        print(f'A soma de {n1} + {n2} é {n1 + n2}')

    elif r == 2:
        print(f'A multiplicação de {n1} X {n2} é {n1 * n2}')

    elif r == 3:
        if n1 > n2:
            print(f'Entre {n1} e {n2} o {n1} é maior')
        else:
            print(f'Entre {n1} e {n2} o {n2} é maior')

    elif r == 4:
        print('Informe os números novamente:')
        n1 = int(input('Primeiro valor: '))
        n2 = int(input('Segundo valor: '))
        
    elif r == 5:
        print('Finalizando...')
        sleep(3)
        
    else:
        print('Opção inválida. Tente novamente')
print('Fim do programa')