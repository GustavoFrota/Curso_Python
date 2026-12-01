from datetime import  date

atual = date.today().year

grupo = []

for c in range(1, 8):
    nascimento = int(input(f'Em que ano a {c}ª pessoa nasceu? '))
    grupo.append(nascimento)

novo = 0
velho = 0

for c in grupo:
    idade = atual - c

    if idade >= 18:
        velho += 1
    else:
        novo += 1

print(f'Ao todo tivemos {velho} pessoas maiores de idade.')
print(f'E também tivemos {novo} pessoas menores de idade')