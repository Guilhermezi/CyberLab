from wordfreq import top_n_list  # Importa listas de palavras
import unicodedata
import tkinter as tk


def sem_acento(palavra):
    # Recebe uma palavra e devolve ela sem acentos
    separada = unicodedata.normalize("NFD", palavra)
    return "".join(
        caractere
        for caractere in separada
        if not unicodedata.combining(caractere)
    )


def cifra_de_cesar(texto: str, deslocamento: int) -> str:
    """
    Recebe um texto e um deslocamento e devolve o texto cifrado.
    """

    resultado = []

    for caractere in texto:
        if "a" <= caractere <= "z":
            base = ord("a")
            nova_letra = chr((ord(caractere) - base + deslocamento) % 26 + base)
            resultado.append(nova_letra)

        elif "A" <= caractere <= "Z":
            base = ord("A")
            nova_letra = chr((ord(caractere) - base + deslocamento) % 26 + base)
            resultado.append(nova_letra)

        else:
            # Mantém espaços, números, pontuação e letras acentuadas como estão
            resultado.append(caractere)

    return "".join(resultado)


# Pega palavras frequentes em português e inglês
comuns = set(top_n_list("pt", 1000000)) | set(top_n_list("en", 1000000))
comuns = {sem_acento(palavra.lower()) for palavra in comuns}


def ao_cifrar():
    mensagem = campo_texto.get().strip()

    if not mensagem:
        resultado_label.config(text="Digite uma mensagem para decifrar.")
        return

    maior = 0
    vencedor = None
    frase_vencedora = ""

    # Testa todas as chaves, de 1 a 25
    for chave in range(1, 26):
        texto_decifrado = cifra_de_cesar(mensagem, -chave)
        contagem = 0

        # Conta quantas palavras conhecidas aparecem no texto
        for palavra in texto_decifrado.lower().split():
            limpa = palavra.strip(".,!?;:\"'()[]{}")
            if sem_acento(limpa) in comuns:
                contagem += 1

        # Se encontrou mais palavras, guarda essa chave e esse texto
        if contagem > maior:
            maior = contagem
            vencedor = chave
            frase_vencedora = texto_decifrado

    if vencedor is None:
        resultado_label.config(
            text="Não encontrei palavras conhecidas no texto."
        )
        return

    campo_chave.delete(0, tk.END)
    campo_chave.insert(0, str(vencedor))

    campo_decifrado.delete(0, tk.END)
    campo_decifrado.insert(0, frase_vencedora)

    resultado_label.config(text=f"A chave provável é {vencedor}.")


# Cria a janela
janela = tk.Tk()
janela.title("Decifrar Cifra")
janela.geometry("450x280")

tk.Label(janela, text="Mensagem para decifrar:").pack(pady=(15, 0))
campo_texto = tk.Entry(janela, width=45)
campo_texto.pack()

tk.Label(janela, text="A mensagem decifrada é:").pack(pady=(15, 0))
campo_decifrado = tk.Entry(janela, width=45)
campo_decifrado.pack()

tk.Label(janela, text="O deslocamento usado foi:").pack(pady=(10, 0))
campo_chave = tk.Entry(janela, width=10)
campo_chave.pack()

tk.Button(janela, text="Decifrar", command=ao_cifrar).pack(pady=15)

resultado_label = tk.Label(janela, text="", wraplength=400)
resultado_label.pack()

janela.mainloop()