from random import randint
from time import sleep
from operator import itemgetter
print('-='*16)
print('    --- JOGO DOS DADOS ---')
print('-='*16)
sleep(1.5)
jogo={'Jogador_1':randint(1,6),
      'Jogador_2':randint(1,6),
      'Jogador_3':randint(1,6),
      'Jogador_4':randint(1,6)}
for k,v in jogo.items():
    print(f'{k} tirou {v} no dado')
    sleep(1)
print('-='*16)
print('\033[32m     RANKING DOS JOGADORES\033[m')
print('-='*16)
ranking=sorted(jogo.items(), key=itemgetter(1), reverse=True)
for k, v in enumerate(ranking):
    print(f'{k+1}º colocado: {v[0]} tirou {v[1]}')
