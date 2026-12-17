dado = str(input('Digite o seu sexo [M/F]: ')).upper().strip()[0]

while dado != 'M' and dado != 'F':
    dado = input('Dados inválidos. Por favor, informe o seu sexo: ')
print(f'Sexo {dado} registrado com sucesso!')