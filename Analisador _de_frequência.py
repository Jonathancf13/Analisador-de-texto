## uma variavel que recebe o paragráfo ##
## exibir a palavra que mais se repete e quantas vezes ela apareceu ##
from collections import Counter

texto = (input("Escreva seu parágrafo:")).lower()
palavras = texto.split()
palavras_contadas= len(palavras)
contagem = Counter (palavras)
média = contagem.most_common(1)

print(" "*4)

for palavra, frequencia in média:
 print(f"O número de palavras é {palavras_contadas}, a palavra {palavra}: apareceu {frequencia} vezes.")
print(" "*2)