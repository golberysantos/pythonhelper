# 1.6 - Manipulação de Strings

> **Módulo:** 1 - Fundamentos | **Nível:** Básico | **Tempo estimado:** 1h
> **Pré-requisitos:** `01-05-estruturas-condicionais-e-repeticao.md`
> **Versão do Python considerada:** 3.9+ (`removeprefix`); f-strings: 3.6+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Explicar por que strings são **imutáveis** e o que isso implica no uso dos métodos.
- Acessar caracteres e trechos com indexação e fatiamento.
- Formatar saídas com f-strings e especificações de formato.
- Limpar e padronizar texto (`strip`, `upper`, `lower`) antes de analisar dados.

---

## 📖 Conceito e Teoria

Em Python, texto é representado pela classe `str`: uma sequência **imutável** de caracteres Unicode. Não existe tipo `char`: um caractere isolado é uma `str` de tamanho 1.

### Sintaxe Básica

```python
curso = "Python"
outro = 'Python'                 # aspas simples ou duplas: equivalentes
texto = """Linha 1
Linha 2"""                       # três aspas: várias linhas
print(type(curso))               # <class 'str'>
```

### Strings de múltiplas linhas

Delimitadas por `"""` ou `'''`. Quebras de linha viram `\n`, e **todos os espaços e recuos** são preservados, inclusive o recuo do código-fonte.

```python
msg = """Olá,
    linha com 4 espaços."""
print(repr(msg))   # 'Olá,\n    linha com 4 espaços.'
```

Para remover o recuo comum, use `textwrap.dedent()`.

### Indexação e fatiamento: `[início:fim:passo]`

```python
curso = "Python"
print(curso[0])      # P  (primeiro)
print(curso[-1])     # n  (último)
print(curso[1:4])    # yth
print(curso[:2])     # Py
print(curso[::-1])   # nohtyP  (inverte; a caixa é preservada)
```

- O índice começa em **0**; o `fim` é **exclusivo**.
- Índices negativos contam a partir do final.
- Fatiamento tolera índices fora do intervalo; indexação simples não: `""[0]` gera `IndexError`, enquanto `""[0:1]` devolve `""`.
- Vale para `list` e `tuple` também.

### Métodos que alteram caixa e espaços

| Método | Efeito | Exemplo |
|--------|--------|---------|
| `upper()` | maiúsculas | `"Python".upper()` → `"PYTHON"` |
| `lower()` | minúsculas | `"Python".lower()` → `"python"` |
| `title()` | primeira letra de cada palavra | `"ola mundo".title()` → `"Ola Mundo"` |
| `capitalize()` | só a primeira letra | `"ola mundo".capitalize()` → `"Ola mundo"` |
| `lstrip()` | remove espaços à **esquerda** | `" Python ".lstrip()` → `"Python "` |
| `rstrip()` | remove à **direita** | `" Python ".rstrip()` → `" Python"` |
| `strip()` | remove dos **dois lados** | `" Python ".strip()` → `"Python"` |

Os nomes são curtos e sem underscore. Não existem `to_upper()` nem `to_lower()`.

### f-strings (Python 3.6+)

O prefixo `f` faz o conteúdo entre `{}` ser avaliado como **expressão**:

```python
curso = "Python"
PI = 3.14159

print(f"Bem-vindo ao curso de {curso.upper()}!")   # Bem-vindo ao curso de PYTHON!
print(f"Valor de PI: {PI:.2f}")                      # Valor de PI: 3.14
print(f"{1234567.891:,.2f}")                         # 1,234,567.89
print(f"{0.256:.1%}")                                # 25.6%
print(f"{{curso}}")                                  # {curso}  (chaves literais)
```

- `:.2f` = ponto fixo com 2 casas, **arredondando**.
- Sem o prefixo `f`, as chaves aparecem literalmente.
- A formatação afeta só a **exibição**; a variável mantém o valor original.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Ler `"""..."""` | *Tokenizer* | Lê literalmente até o delimitador final, sem aplicar regras de indentação |
| `curso[::-1]` | Interpretador + `str.__getitem__` | Converte em `slice(None, None, -1)` e devolve uma **nova** `str` |
| `curso.upper()` | Método de `str` | Devolve uma **nova** string; a original não muda |
| `f"{x:.2f}"` | *Parser* + `format()` | Avalia `x` e chama `float.__format__(x, ".2f")` |
| Exibir | `print()` | Converte com `str()` e escreve em `sys.stdout` |

### Imutabilidade: o resultado que some

```python
curso = "Python"
curso.upper()            # devolve "PYTHON", mas o resultado é descartado
print(curso)             # Python

curso = curso.upper()    # agora sim: o nome aponta para a nova string
print(curso)             # PYTHON
```

---

## 💻 Exemplos Práticos

### Exemplo 1: Padronizar categorias antes de agrupar

```python
estados = ["sp", " SP", "Sp ", "rj"]
limpos = [e.strip().upper() for e in estados]
print(limpos)          # ['SP', 'SP', 'SP', 'RJ']
print(set(limpos))     # {'SP', 'RJ'} (ordem não garantida)
```

Sem a limpeza, `"sp"`, `" SP"` e `"Sp "` seriam **três categorias** diferentes.

### Exemplo 2: Relatório formatado

```python
total = 1234567.891
taxa = 0.256
print(f"Total: R$ {total:,.2f} | Taxa: {taxa:.1%}")
# Total: R$ 1,234,567.89 | Taxa: 25.6%
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Chamar `curso.upper()` sem atribuir | `str` é imutável | `curso = curso.upper()` |
| `lstrip("xy")` remover "prefixo" | O argumento é um **conjunto de caracteres** | Para prefixo exato: `removeprefix()` (3.9+) |
| Esquecer o `f` na f-string | Sem ele, `{}` é texto literal | Conferir o prefixo |
| `curso[0:6:-1]` devolver `""` | Com passo negativo, início e fim padrão mudam | Usar `curso[::-1]` |
| `reversed(curso)` não devolver `str` | Devolve um iterador | `"".join(reversed(curso))` ou `curso[::-1]` |
| `f"{2.675:.2f}"` dar `2.67` | `2.675` não é representável exatamente em binário | Usar `Decimal` para dinheiro |
| `"straße".upper()` mudar o tamanho | Regras Unicode: `ß` vira `SS` | Para comparar sem caixa, usar `casefold()` |
| Recuo do código entrar em `"""..."""` | Espaços são preservados | `textwrap.dedent()` ou `strip()` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **f-strings** em vez de concatenação ou `%`: mais legíveis. *Contexto:* em *logging*, o formato com `%s` e argumentos evita montar a string se o nível estiver desligado.
- **`casefold()`** para comparação sem diferenciar caixa. *Contexto:* para textos só em ASCII, `lower()` basta.
- **`strip()` na leitura de dados** (CSV, planilhas, formulários) como primeiro passo de limpeza.
- **Evitar concatenar em laços longos** (`s += parte`): prefira `"".join(partes)`. *Contexto:* para poucas concatenações, a diferença é irrelevante.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Algum método de `str` foi chamado sem guardar o resultado?
- [ ] Há limpeza de espaços e caixa antes de agrupar ou comparar categorias?
- [ ] As f-strings usam o formato certo (`:.2f`, `:,`, `:.1%`)?
- [ ] Valores monetários foram arredondados com `float`? Considere `Decimal`.
- [ ] O fatiamento tem o passo e os limites que a intenção exige?

---

## 📝 Perguntas de Fixação

**1.** `texto = " Python ".lstrip()`. Qual o valor de `texto`?

a) `" Python"`  b) `" Python "`  c) `"Python"`  d) `"Python "`  e) Nenhuma das alternativas.

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `"Python "`

**Por quê:** `lstrip()` remove só à esquerda. a) seria `rstrip()`; c) seria `strip()`.

</details>

**2.** `curso = "Python"` e `print(f"Bem vindo ao curso de {curso.upper()}!")`. O que é exibido?

a) `Bem vindo ao curso de {curso.upper()}!`  b) Nenhuma das alternativas  c) `Bem vindo ao curso de PYTHON!`  d) `... de python!`  e) `... de Python!`

<details>
<summary>Ver resposta</summary>

**Resposta: c)**

**Por quê:** a expressão entre chaves é avaliada. a) ocorreria sem o prefixo `f`.

</details>

**3.** Strings de múltiplas linhas usam 3 aspas e todos os espaços em branco são incluídos. Verdadeiro ou falso?

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Por quê:** o tokenizer lê o literal sem regras de indentação, preservando quebras e recuos.

</details>

**4.** `curso = "Python"` e `print(curso[::-1])`. O que é exibido?

a) `python`  b) `nohtyp`  c) Nenhuma das alternativas  d) `Python`  e) `nohtyP`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `nohtyP`

**Por quê:** o slicing só reordena; não altera a caixa.

</details>

**5.** Qual método da classe string converte todos os caracteres para maiúsculo?

a) `to_lower()`  b) `to_upper()`  c) Nenhuma das alternativas  d) `lower()`  e) `upper()`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `upper()`

</details>

**6.** `PI = 3.14159` e `print(f"Valor de PI: {PI:.2f}")`. O que é exibido?

a) `3.14159`  b) `3`  c) `3.0`  d) `3.14159`  e) `3.14`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `Valor de PI: 3.14`

**Nota:** as alternativas a) e d) estavam duplicadas no enunciado original.

</details>

**7.** Como acessar o primeiro caractere de `curso = "Python"`?

a) Nenhuma das alternativas  b) `curso[-1]`  c) `curso[1]`  d) `curso.first()`  e) `curso[0]`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `curso[0]`

**Rigor técnico:** `curso[0]` é indexação; o fatiamento seria `curso[0:1]`.

</details>

---

## 🧠 Resumo Rápido

- `str` é **imutável**: métodos devolvem nova string, e é preciso atribuir.
- Índice começa em 0; `[::-1]` inverte; fatiamento tolera limites, indexação não.
- `strip()`/`lstrip()`/`rstrip()` removem espaços; `upper()`/`lower()` mudam a caixa.
- `"""..."""` preserva quebras e recuos.
- f-strings: prefixo `f`, expressão em `{}`, formato após `:`.
- Padronizar texto é o primeiro passo da limpeza de dados.

---

## 🔗 Referências e Próximos Passos

- Métodos de `str`: https://docs.python.org/3/library/stdtypes.html#string-methods
- Mini-linguagem de formatação: https://docs.python.org/3/library/string.html#formatspec
- Próxima aula: `02-01-listas.md`
