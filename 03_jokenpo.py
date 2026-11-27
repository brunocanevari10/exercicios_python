from time import sleep
from random import randint
n=('PEDRA','PAPEL','TESOURA')
print('''Escolha uma das opções:
[0] PEDRA
[1] PAPEL
[2] TESOURA''')
c=randint(0,2)
j=int(input('Escolha sua opção: '))
sleep(1)
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
print('<>'*20)
print(f'o computador escolheu {n[c]}')
print(f'o jogador escolheu {n[j]}')
print('<>'*20)
if c==0:
    if j==0:
        print('\033[36mEMPATE')
    elif j==1:
        print('JOGADOR \033[33mVENCEU')
    else:
        print('COMPUTADOR \033[31mVENCEU')
elif c==1:
    if j==0:
        print('COMPUTADOR \033[31mVENCEU')
    elif j==1:
        print('\033[36mEMPATE')
    else:
        print('JOGADOR \033[33mVENCEU')
elif c==2:
    if j==0:
        print('JOGADOR \033[33mVENCEU')
    elif j==1:
        print('COMPUTADOR \033[31mVENCEU')
    else:
        print('\033[36mEMPATE')

