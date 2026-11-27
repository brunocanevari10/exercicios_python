print('='*30)
print('Bem-vindo ao seu banco'.center(30))
print('='*30)
valor=int(input('Qual valor você quer sacar? R$'))
while valor<=0:
    valor=int(input('Digite um valor maior que zero. R$'))
céd=100
totcéd=0
total=valor
while True:
    if total>=céd:
        total-=céd
        totcéd+=1
    else:
        if totcéd>0:
            print(f'Total de {totcéd} cédula(s) de R${céd:.2f}')
        if total==0:
            break
        if céd==100:
            céd=50
        elif céd==50:
            céd=20
        elif céd==20:
            céd=10
        elif céd==10:
            céd=5
        elif céd==5:
            céd=1
        totcéd=0
print('='*18)
print('Volte sempre!'.center(18))
print('='*18)