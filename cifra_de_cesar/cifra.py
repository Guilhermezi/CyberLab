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

# Segunda parte agora com interface tkinter
import tkinter as tk

janela = tk.Tk()  # Cria a janela principal
janela.title("Cifra de César")  # Título da janela
janela.geometry("400x250")  # Largura x altura em pixels

tk.Label(janela, text="Mensagem:").pack(pady=(15, 0))  # Texto fixo; pady = espaço (15 acima, 0 abaixo)
campo_texto = tk.Entry(janela, width=40)  # Cria o campo de digitação (largura em caracteres)
campo_texto.pack()  # Coloca o campo na janela

tk.Label(janela, text="Deslocamento:").pack(pady=(10, 0))
campo_chave = tk.Entry(janela, width=10)
campo_chave.pack()

def ao_cifrar():
    texto = campo_texto.get()  # Lê o que foi digitado
    try:
        chave = int(campo_chave.get())  # Converte para número inteiro
    except ValueError:  # Se não for um número, avisa e para
        resultado_label.config(text="O deslocamento precisa ser um número inteiro.")
        return

    resultado_label.config(text=cifra_de_cesar(texto, chave))  # Mostra o resultado no label já existente

tk.Button(janela, text="Cifrar", command=ao_cifrar).pack(pady=15)  # O clique chama ao_cifrar

resultado_label = tk.Label(janela, text="", wraplength=360)  # Label vazio que receberá o resultado
resultado_label.pack()

janela.mainloop()  # Mantém a janela aberta, esperando cliques e digitação