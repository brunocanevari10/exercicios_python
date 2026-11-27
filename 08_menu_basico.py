from time import sleep

n1 = int(input('Digite seu primeiro número: '))
n2 = int(input('Digite seu segundo número: '))
opção = 0
while opção != 5:
    print('''        [1] Somar os números
        [2] Multiplicar os números
        [3] Qual o maior número
        [4] Novos números
        [5] Sair do programa''')
    opção = int(input('Qual é sua opção? '))
    if opção == 1:
        print(f'A soma entre {n1} + {n2} é {n1 + n2}')
    elif opção == 2:
        print(f'O produto de {n1} x {n2} é {n1 * n2}')
    elif opção == 3:
        if n1 > n2:
            print(f'{n1} é maior que {n2}')
        elif n2 > n1:
            print(f'{n2} é maior que {n1}')
        else:
            print('Os dois números são iguais')
    elif opção == 4:
        n1 = int(input('Informe seu primeiro número: '))
        n2 = int(input('Informe seu segundo número: '))
    elif opção == 5:
        print('Finalizando')
    else:
        print('Opção inválida, tente novamente.')
sleep(1.5)
print('Fim do programa. Volte sempre!')
