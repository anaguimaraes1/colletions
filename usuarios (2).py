usuarios_data_science = [15, 23, 43, 56]
usuarios_machine_learning = [13,23, 56, 42]

assistiram = usuarios_data_science.copy()
assistiram.extend(usuarios_machine_learning)
assistiram

len(assistiram)

set(assistiram)

usuarios_data_science = {15, 23, 43, 56}
usuarios_machine_learning = {13,23, 56, 42}

usuarios_machine_learning

for usuario in set(assistiram):
 print(usuario)

usuarios_data_science = {15, 23, 43, 56}
usuarios_machine_learning = {13,23, 56, 42}

usuarios_data_science | usuarios_machine_learning

usuarios_data_science & usuarios_machine_learning
 
usuarios_data_science - usuarios_machine_learning

fez_ds_mas_nao_fez_ml = usuarios_data_science - usuarios_machine_learning
15 in fez_ds_mas_nao_fez_ml

usuarios_data_science ^ usuarios_machine_learning

usuarios =  {1,5,6,76,34,52,13,17}
len(usuarios)

usuarios.add(13)
len(usuarios)

usuario.add(765)
len(usuarios)

usuarios

usuarios = frozenset(usuarios)

type(usuarios)

meu_texto = "Bem vindo meu nome é Guilherme eu gosto muito de nomes e tenho o meu cachorro e gosto muito de cachorro"
meu_texto.split()

set(meu_texto.split())

aparicoes = {
  "Guilherme" : 1,
  "cachorro" : 2,
  "nome" : 2,
  "vindo" : 1
}

type(aparicoes)

aparicoes = dict(Guilherme = 2, cachorro = 1)

aparicoes["Carlos"] = 1

aparicoes["Carlos"] = 2

del aparicoes["Carlos"]

"cachorro" in aparicoes

"Carlos" in aparicoes

for elemento in aparicoes :
 print(elemento)


for elemento in aparicoes.keys() :
 print(elemento)


for elemento in aparicoes.values() :
 print(elemento)

1 in aparicoes.values()

for elemento in aparicoes.keys():
  valor = aparicoes[elemento]
  print(elemento, valor)
   
for elemento in aparicoes.keys():
  valor = aparicoes[elemento]
  print(elemento, valor)   

     
for elemento in aparicoes.itens():
  print(elemento) 


for chave, valor in aparicoes.itens():
  print(chave, "=", valor)

  ["palavra {}" .format(chave) for chave in aparicoes.keys()]

meu_texto = "Bem vindo meu nome é Guilherme eu gosto muito de nomes e tenho o meu cachorro e gosto muito de cachorro"
meu_texto =  meu_texto.lower()

aparicoes = {}

for palavra in meu_texto.split():
   ate_agora = aparicoes.get(palavra, 0)
   aparicoes[palavra] = ate_agora + 1

from collections import defaultdict

aparicoes = defaultdict(int)

for palavra in meu_texto.split():
   ate_agora = aparicoes[palavra]
   aparicoes[palavra] = ate_agora + 1

int()

dicionario = defaultdict(int)
dicionario['guilherme']

dicionario['guilherme'] = 15
dicionario['guilherme']

aparicoes = defaultdict(int)

for palavra in meu_texto.split():
   aparicoes[palavra] += 1  

aparicoes

class conta:
  
 
  class Conta:
   def __init__(self):
    print("Criando uma conta")

    contas = defaultdict(conta)

    from collections import Counter

   aparicoes = Counter()
   for palvra in meu_texto.split():
     aparicoes[palavra] += 1

     aparicoes 


   aparicoes = Counter(meu_texto.split())
  
aparicoes 

texto1 = """
As carreiras da Alura são muito mais que uma coleção de cursos. 
É um caminho completo e estruturado de aprendizagem, pensado 
para quem quer dominar algum tema em tecnologia do básico ao avançado.

Imagine ter um roadmap que te guia através de cada etapa
 necessária para se tornar profissional em uma área específica?

Isso é exatamente o que uma carreira oferece: uma 
jornada guiada, com conteúdos organizados em 
ordem lógica e checkpoints práticos.

São 22 carreiras em 8 áreas diferentes. 
Pensadas para quem quer evoluir com propósito claro, 
aprendendo com profissionais experientes que atuam em empresas de referência.
"""

texto2 = """
Os modelos generalistas são, como o próprio nome sugere,
 aqueles treinados para lidar com uma vasta gama de tarefas e contextos.

Eles funcionam como canivetes suíços da Inteligência Artificial,
 sendo capazes de responder perguntas, gerar texto, traduzir, 
 resumir conteúdos e até escrever código.

Tudo isso é possível graças ao treinamento massivo em datasets 
generalistas, como textos da internet, livros, artigos e
 até repositórios de código.
"""
texto1.split( )

for palavra in texto1.split():

def analisa_frequencia_de_letras(texto):
  aparicoes = Counter(texto.lower())
  total_de_caracteres = sum(aparicoes.values())

  proporcoes = [(letra, frequencia / total_de_caracteres) for letra, frequencia in aparicoes.items()]
  proporcoes = Counter(dict(proporcoes))
  mais_comuns = proporcoes.most_common(10)
  for caractere, proporcao in mais_comuns:
    print("{} => {:.2f}%".format(caractere, proporcao * 100))
analisa_frequencia_de_letras(texto1)