velocidade = float(input("Qual a velocidade do carro? "))
if velocidade > 70:
    print(f'Você foi multado por excesso! O valor da multa é de R${(velocidade - 70) * 7:.2f}')
else:
    print('Tenha um bom dia, dirija com segurança.')
