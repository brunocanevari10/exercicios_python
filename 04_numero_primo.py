num=int(input('Digite um número inteiro positivo: '))
tot=0
for n in range(1, num+1):
    if num%n==0:
        print('\033[34m', end=' ')
        tot+=1
    else:
        print('\033[31m', end=' ')
    print(f'{n}', end=' ')
print(f'\n\033[mO número {num} tem {tot} divisores positivos')
if tot==2:
    print('Por isso ele é um número primo')
else:
    print('Por isso ele não é um número primo')

