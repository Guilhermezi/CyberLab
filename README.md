# 🛡️ CyberLab

Repositório dedicado aos meus estudos, laboratórios e práticas de **Cibersegurança**, **Criptografia** e **Programação em Python**.

---

## 📂 Projetos e Scripts

### 1. Cifra de César (`cifra.py`)
Implementação em Python do algoritmo clássico de substituição da **Cifra de César**, desenvolvido para praticar manipulação de strings, tabela ASCII (`ord()` e `chr()`) e aritmética modular (`% 26`).

**Funcionalidades:**
- Criptografa e descriptografa mensagens (basta usar deslocamento negativo para reverter).
- Preserva letras maiúsculas e minúsculas separadamente.
- Mantém espaços, números e pontuações intactos.

---

## 🚀 Como executar os scripts

### Pré-requisitos
- Ter o **Python 3** instalado na máquina.

### Passo a passo
1. Clone este repositório:
   ```bash
   git clone https://github.com
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd CyberLab
   ```
3. Execute o script desejado:
   ```bash
   python cifra_de_cesar/cifra.py
   ```

---

## 💻 Exemplo de uso (`cifra.py`)

```text
Digite uma mensagem: Guilherme
Digite o deslocamento (ex: 3): 3
Resultado: Jxlokhuph
```

---

## 📌 Próximos passos
- [ ] Adicionar função de força bruta (*brute force*) para quebrar a Cifra de César automaticamente.
- [ ] Implementar outras cifras clássicas (como Cifra de Vigenère e ROT13).
- [ ] Adicionar scripts voltados para resolução de desafios de CTF.
