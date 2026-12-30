from wordfreq import top_n_list #import lista de palavras
import unicodedata  # Biblioteca padrão do Python com informações sobre caracteres (acentos etc.)

def sem_acento(palavra): # Recebe uma palavra e devolve ela sem acentos
    separada = unicodedata.normalize("NFD", palavra) # Separa cada letra do seu acento: "í" vira "i" + "´"
    return "".join(c for c in separada if not unicodedata.combining(c)) # Junta só o que não é acento

def cifra_de_cesar(texto: str, deslocamento: int) -> str:
    ''' 
    Essa parte inicia a função de cifra e adiciona os parametros de texto incial e de deslocamento para realizar a cifra.
    Função essa que retorna ao final uma string (indicada por -> str).
    '''
    resultado = []                                                            #Lista vazia que vai guardando as letras já convertidas

    for caractere in texto:                                                   #Passa por cada caractere dentro do texto passado
        if 'a' <= caractere <= 'z':                                           #Forma simples de ver se o caracter é minúsculo e tbm de determinar um range de 'a' a  'z'
            base = ord('a')                                                   #Guarda o valor de 'a' na tabela ASCII e serve com "ponto zero" na contagem
            nova_letra = chr((ord(caractere) - base + deslocamento) %26 + base)  # Pega o caractere, subtrai a base, soma o deslocamento, pega o resto por 26 e soma a base de volta
            resultado.append(nova_letra)                                      #Por fim adicionamos a nova letra ao resultado
        elif 'A' <= caractere <= 'Z':                                         #Mesma coisa só que para maiúscula 
            base = ord('A')                                                   #Agora o "ponto zero" é o 'A' maiúsculo
            nova_letra = chr((ord(caractere) - base + deslocamento) %26 + base)  #Mesma conta de cima, o %26 faz o alfabeto dar a volta (depois do Z vem o A)
            resultado.append(nova_letra)                                      #Adiciona a letra maiúscula ao resultado
        else:                                                                 #Se não for letra (espaço, número, pontuação ou letra com acento)
            resultado.append(caractere)                                       #Entra no resultado do jeito que está, sem cifrar

    return "".join(resultado)                                                 #Junta todos os caracteres separados da lista em uma única string e devolve esse texto final como resposta da função 


comuns = set(top_n_list("pt", 1000000)) | set(top_n_list("en", 1000000)) # Pega até 1 milhão de palavras de cada idioma (ou todas que a biblioteca tiver). set é um conjunto, que deixa a busca com in muito mais rápida que numa lista.
comuns = {sem_acento(p) for p in comuns} # Cria um novo conjunto com todas as palavras sem acento
mensagem = input("Digite a palavra que quer decifrar: ") #Pede o texto cifrado para o usuário
contagem = 0                #Quantas palavras conhecidas a chave atual achou
maior = 0                   #Recorde: a maior contagem até agora
vencedor = None             #Chave que fez o recorde (None = ninguém ainda)
frase_vencedora = ""        #Texto decifrado pela chave vencedora

for chave in range(1, 26):  #Testa todas as chaves, de 1 a 25 (o 26 fica de fora)
    # 1. Guarda o texto decifrado e zera a contagem para cada nova chave
    texto_decifrado = cifra_de_cesar(mensagem, -chave) #O sinal de menos desfaz a cifra
    contagem = 0
    
    # 2. Conta as palavras comuns no texto DECIFRADO
    for palavra in texto_decifrado.lower().split(): #Deixa minúsculo e separa nos espaços
        limpa = palavra.strip(".,!?")               #Tira a pontuação das pontas
        if sem_acento(limpa) in comuns:             #Se a palavra existe no dicionário...
            contagem += 1                           #...ganha 1 ponto

    if contagem > maior:                    #Bateu o recorde? Então guarda os dados dessa chave
        maior = contagem                    #Novo recorde
        vencedor = chave                    #Quem fez o recorde
        frase_vencedora = texto_decifrado   #O texto que ela gerou
            
    # 3. Imprime tudo na mesma linha usando end="" no primeiro print
    print(f"Chave {chave}: {texto_decifrado}", end="")
    print(f", com uma pontuação de {contagem}")

if vencedor is None:        #Nenhuma chave fez ponto
    print("=======================================")
    print("Nenhuma palavra está em nosso dicionário, procure a resposta nas chaves acima")
else:                       #Alguma chave fez ponto, mostra a campeã
    print("=======================================")
    # \033[1;32m ativa Negrito + Verde | \033[0m reseta a cor ao normal
    print(f"O vencedor foi a chave {vencedor}: \033[1;32m{frase_vencedora}\033[0m, com um total de: {maior} pontos")