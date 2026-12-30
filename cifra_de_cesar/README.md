# 🔐 Cifra de César

Projeto de estudo com duas partes: **cifrar** mensagens e **quebrar** a cifra sem saber a chave.

## 📂 Arquivos

| Arquivo | O que faz |
|---|---|
| `cifra.py` | Interface gráfica (Tkinter) para cifrar mensagens |
| `decifrar.py` | Testa as 25 chaves e escolhe a resposta mais provável |

## 🚀 Como executar

Você precisa do **Python 3**. Dentro da pasta `cifra_de_cesar`:

```bash
pip install wordfreq
python cifra.py
python decifrar.py
```

A `wordfreq` é usada apenas pelo `decifrar.py`.

## ⚙️ Como funciona

**Cifrar:** cada letra avança um número fixo de posições no alfabeto (a chave). Depois do Z, volta para o A (`% 26`). Maiúsculas e minúsculas são preservadas. Espaços, números, pontuação e letras acentuadas não mudam.

**Quebrar:**
1. Testa as chaves de 1 a 25 (força bruta).
2. Conta quantas palavras de cada resultado existem em um dicionário de português e inglês.
3. Mostra todas as tentativas e destaca a de maior pontuação.

## 💻 Exemplo

Com a chave 5, `Guilherme` vira `Lznqmjwrj`.

No `decifrar.py`:

```text
Digite a palavra que quer decifrar: eulguz
...
Chave 13: rhythm, com uma pontuação de 1
...
O vencedor foi a chave 13: rhythm, com um total de: 1 pontos
```

## ⚠️ Limitações

- Palavras fora do dicionário não são reconhecidas.
- Em mensagens curtas, mais de uma chave pode pontuar. Em caso de empate, vence a primeira.
- A Cifra de César **não é segura**: com só 25 chaves, é quebrada num instante.

## 📌 Próximos passos

- [ ] Botão **Quebrar cifra** na interface
- [ ] Decifrar várias mensagens sem reiniciar o programa