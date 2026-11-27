from lib.interface import *
from lib.arquivo import *
from time import sleep
arq='cadastropessoas.txt'
if not arquivoExiste(arq):
    criarArquivo(arq)
while True:
    resposta=menu(['Mostrar pessoas cadastradas','Cadastrar nova pessoa','Sair do sistema'])
    if resposta==1:
        lerArquivo(arq)
    elif resposta==2:
        cabeçalho('NOVO CADASTRO')
        nome = input('Nome: ').strip()
        while nome == '' or ';' in nome:
            nome = input('Nome inválido, digite novamente: ').strip()
        idade = leiaInt('Idade: ')
        while idade < 0:
            idade = leiaInt('Digite uma idade válida: ')
        cadastrar(arq, nome, idade)
    elif resposta==3:
        cabeçalho('Saindo do sistema... Até logo!')
        break
    else:
        print('\033[31mERRO! Digite uma opção válida.\033[m')
    sleep(1)