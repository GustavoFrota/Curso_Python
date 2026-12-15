soma_idade = 0
media_idade = 0
idade_homem = 0
nome_homem = ''
totmulher20 = 0
for c in range(1, 5):
    print(f'----- {c}ª PESSOA -----')
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    sexo = input('Sexo [M/F]:').upper().strip()
    soma_idade += idade
    if c == 1 and sexo == 'M':
        idade_homem = idade
        nome_homem = nome
    if sexo == 'M' and idade > idade_homem:
        idade_homem = idade
        nome_homem = nome
    if sexo == 'F' and idade < 20:
        totmulher20 += 1

media_idade = soma_idade / 4
print(f'A média da idade do grupo é {media_idade}')
print(f'O homem mais velho é {nome_homem} e ele tem {idade_homem} anos')
print(f'Ao todo são {totmulher20} mulheres com menos de 20 anos')