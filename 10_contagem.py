from time import sleep
def contador(i, f, p):
    """

    :param i: qual número será o início da contagem
    :param f: qual número será o último da contagem
    :param p: de quanto em quanto a contagem vai ser (passo)
    :return: exibe a contagem dos números selecionados
    """
    if p<0:
        p*=-1
    if p==0:
        p=1
    print(f'A contagem de {i} até {f} de {p} em {p}')
    sleep(2)
    if i<f:
        cont=i
        while cont<=f:
            print(f'{cont} ', end='')
            cont+=p
            sleep(0.6)
        print('FIM!')
    else:
        cont=i
        while cont>=f:
            print(f'{cont} ', end='')
            cont -= p
            sleep(0.6)
        print('FIM!')
    print()



contador(1,10,1)
contador(10,0, 2)
print('Agora é sua vez de personalizar a contagem!')
ini=int(input('Início:  '))
fim=int(input('Fim:     '))
passo=int(input('Passo:   '))
contador(ini, fim, passo)