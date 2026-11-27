valor=float(input('Digite o valor do produto: '))
print('''Forma de pagamento:
[1] À vista no dinheiro (10% de desconto)
[2] À vista no cartão (5% de desconto)
[3] Parcelado em 2x no cartão
[4] 3x ou mais no cartão com 20% de juros''')
opção=int(input('Qual sua opção? '))
if opção==1:
    preço=valor-(valor*0.10)
    print(f'Com o valor da sua compra de R${valor:.2f}, você irá pagar R${preço:.2f}')
elif opção==2:
    preço=valor-(valor*0.05)
    print(f'Com o valor da sua compra de R${valor:.2f}, você irá pagar R${preço:.2f}')
elif opção==3:
    preço=valor/2
    print(f'Com o valor da sua compra de R${valor:.2f}, você irá pagar em 2x de R${preço:.2f}')
elif opção==4:
    preço=valor+(valor*0.2)
    totparc=int(input('Quantas parcelas? '))
    parcelas=preço/totparc
    print(f'Com a sua compra de R${valor:.2f}, você vai pagar R${parcelas:.2f} em {totparc}x, totalizando R${preço:.2f}')