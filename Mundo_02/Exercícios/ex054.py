grupo = []

for c in range(1, 6):
    peso = float(input(f'Peso da {c}ª pessoa: ').replace(',', '.'))
    grupo.append(peso)

print(f'O maior peso lido foi {max(grupo)}')
print(f'O menor peso lido foi {min(grupo)}')