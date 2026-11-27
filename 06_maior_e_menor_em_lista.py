valores=[]
maior=0
menor=0
for c in range(5):
    valores.append(int(input('Digite um valor: ')))
    if c==0:
        maior=menor=valores[c]
    else:
        if valores[c]>maior:
            maior=valores[c]
        if valores[c]<menor:
            menor=valores[c]
print(f'Sua lista é: {valores}')
print(f'O maior número digitado foi {maior}, na(s) posição(ões) ', end='')
for k, v in enumerate(valores):
    if v==maior:
        print(f'{k+1}...', end='')
print()
print(f'o menor valor digitado foi {menor} na(s) posição(ões) ', end='')
for k, v in enumerate(valores):
    if v==menor:
        print(f'{k+1}...', end='')
print()
