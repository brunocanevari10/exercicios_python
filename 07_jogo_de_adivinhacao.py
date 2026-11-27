from random import randint
from time import sleep
c=randint(1,10)
print('Sou o seu computador e vou pensar em um número entre 1 e 10... tente acertar!')
sleep(1)
acertou=False
t=0
while not acertou:
    j=int(input('Dê o seu chute: '))
    t+=1
    if j==c:
        acertou=True
    else:
        if j<c:
            print('Mais...tente novamente')
        else:
            print('Menos...tente novamente')
print(f'Parabéns, você acertou em {t} tentativa(s)!!')