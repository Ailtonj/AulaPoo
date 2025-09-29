import random

def sortear_equipes(participantes, num_equipes):
  """
  Sorteia equipes de forma aleatória a partir de uma lista de participantes.

  Args:
    participantes: Uma lista com o nome de todos os participantes.
    num_equipes: O número de equipes que você quer formar.

  Returns:
    Uma lista de listas, onde cada lista interna representa uma equipe.
  """
  # Embaralha a lista de participantes para garantir um sorteio aleatório
  random.shuffle(participantes)
  
  equipes = [[] for _ in range(num_equipes)]
  
  # Distribui os participantes um por um nas equipes
  for i, participante in enumerate(participantes):
    equipes[i % num_equipes].append(participante)
    
  return equipes

# --- Exemplo de uso ---

# 1. Defina a lista de participantes
lista_participantes = ['Olivia', 'Esther','Heloisa','Rayani','Victor','Henrique','Pedro','David', 'laura', 'Amanda', 'Amanda Lira', 'Breno','Daniel', "Maria Elisa", 'Julia','Maria Sophia','Wamberton',
]
  
  # 2. Defina o número de equipes
numero_de_equipes = 4
  
  # 3. Chame a função para sortear
equipes_sorteadas = sortear_equipes(lista_participantes, numero_de_equipes)
  
  # 4. Imprima o resultado
print(f"Sorteio para {numero_de_equipes} equipes:")
for i, equipe in enumerate(equipes_sorteadas, 1):
    print(f"Equipe {i}: {', '.join(equipe)}")