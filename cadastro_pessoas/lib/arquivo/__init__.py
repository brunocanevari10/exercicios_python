from cadastro_pessoas.lib.interface import *


def arquivoExiste(nome):
    try:
        a=open(nome,'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True


def criarArquivo(nome):
    try:
        a=open(nome, 'wt+')
        a.close()
    except OSError:
        print('Houve um erro na criação do arquivo!')
    else:
        print(f'Arquivo {nome} criado com sucesso!')


def lerArquivo(nome):
    try:
        with open(nome, 'rt') as a:
            cabeçalho('PESSOAS CADASTRADAS')
            for registro in a:
                dado=registro.split(';')
                dado[1]=dado[1].replace('\n', '')
                print(f'{dado[0]:<30} {dado[1]:>3}')
    except OSError:
        print('Houve um erro na leitura do arquivo!')


def cadastrar(arq, nome='desconhecido', idade=0):
    try:
        with open(arq, 'at') as a:
            a.write(f'{nome};{idade} anos\n')
    except OSError:
        print('Houve um erro ao salvar o cadastro!')
    else:
        print(f'Novo registro de \033[32m{nome}\033[m realizado com sucesso!')