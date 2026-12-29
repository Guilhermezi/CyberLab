def cifra_de_cesar(texto: str, deslocamento: int) -> str:
    resultado = []
    ''' 
    Essa parte inicia a função de cifra e adiciona os parametros de texto incial e de deslocamento para realizar a cifra.
    Função essa que retorna ao final uma string (indicada por -> str).
    '''
    for caractere in texto:                                                   #Passa por cada caractere dentro do texto passado
        if 'a' <= caractere <= 'z':                                           #Forma simples de ver se o caracter é minúsculo e tbm de determinar um range de 'a' a  'z'
            base = ord('a')                                                     #Guarda o valor de 'a' na tabela ASCII e serve com "ponto zero" na contagem
            nova_letra = chr((ord(caractere) - base + deslocamento) %26 + base)  # Pega o caractere, subtrai a base, soma o deslocamento, pega o resto por 26 e soma a base de volta
            resultado.append(nova_letra)                                      #Por fim adicionamos a nova letra ao resultado
        elif 'A' <= caractere <= 'Z':                                         #Mesma coisa só que para maiúscula 
            base = ord('A')
            nova_letra = chr((ord(caractere) - base + deslocamento) %26 + base)
            resultado.append(nova_letra)
        else:
            resultado.append(caractere)

    return "".join(resultado)                                                 #Junta todos os caracteres separados da lista em uma única string e devolve esse texto final como resposta da função 


texto_usuario = input("Digite uma mensagem: ")
chave = int(input("Digite o deslocamento (ex: 3): "))

mensagem_cifrada = cifra_de_cesar(texto_usuario, chave)
print("Resultado:", mensagem_cifrada)
