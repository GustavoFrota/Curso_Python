grupo = []

for c in range(1, 6):
    peso = float(input(f'Peso da {c}ª pessoa: ').replace(',', '.'))
    grupo.append(peso)

pesado = max(grupo)
leve = min(grupo)

print(f'O maior peso lido foi {pesado}')
print(f'O menor peso lido foi {leve}')