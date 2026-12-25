# 2.1 - Listas

> **Módulo:** 2 - Estruturas de Dados e Funções | **Nível:** Básico | **Tempo estimado:** 1h
> **Pré-requisitos:** `01-06-manipulacao-de-strings.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Criar listas e acessar elementos por índice positivo, negativo e fatiamento.
- Aplicar os métodos mais comuns para adicionar, remover e ordenar.
- Escrever *list comprehensions* com filtro e com expressão condicional.
- Evitar armadilhas de referência compartilhada e de métodos que devolvem `None`.

---

## 📖 Conceito e Teoria

A `list` é uma sequência **ordenada**, **mutável** e **heterogênea**: aceita qualquer tipo de objeto, inclusive outras listas, funções e classes.

### Sintaxe Básica

```python
frutas = ["maçã", "laranja", "uva", "pera"]
mista = [1, "a", 3.5, None, [2, 3], {"k": "v"}]

print(frutas[0])     # maçã   (primeiro)
print(frutas[-1])    # pera   (último)
print(frutas[3])     # pera   (último, pelo índice positivo)
print(frutas[1:3])   # ['laranja', 'uva']
print(len(frutas))   # 4
```

Com 4 elementos, os índices válidos são `0` a `3` (ou `-4` a `-1`). `frutas[4]` gera `IndexError`.

### Métodos principais

| Método | Efeito | Devolve |
|--------|--------|---------|
| `append(x)` | adiciona ao final | `None` |
| `insert(i, x)` | insere na posição `i` | `None` |
| `extend(iteravel)` | adiciona vários ao final | `None` |
| `remove(x)` | remove a 1ª ocorrência (`ValueError` se não houver) | `None` |
| `pop(i=-1)` | remove e **devolve** o item | o item |
| `sort()` | ordena **no lugar** | `None` |
| `reverse()` | inverte no lugar | `None` |
| `index(x)` / `count(x)` | posição / ocorrências | `int` |

```python
nums = [3, 1, 2]
nums.append(4)
nums.sort()
print(nums)                      # [1, 2, 3, 4]
print(sorted([3, 1, 2]))         # [1, 2, 3]  (sorted devolve NOVA lista)
```

### List comprehension

Estrutura: `[expressão for item in iterável if filtro]`.

```python
numeros = [n**2 if n > 6 else n for n in range(10) if n % 2 == 0]
print(numeros)   # [0, 2, 4, 6, 64]
```

Os dois `if` são diferentes:
- `if ... else` **antes** do `for`: faz parte da **expressão de saída** (transforma o valor; exige `else`).
- `if` **depois** do `for`: **filtro** (decide se o item entra; não aceita `else`).

Ordem de execução: fonte (`range(10)`), filtro (`n % 2 == 0` deixa `0, 2, 4, 6, 8`), expressão de saída (`8` vira `64`).

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Armazenar elementos | CPython | Array dinâmico de **referências** (ponteiros), e não dos valores |
| Acessar `lista[i]` | `list.__getitem__` | Usa `i` como deslocamento: O(1) |
| Índice negativo | CPython | Soma `len(lista)` ao índice (`-1 + 4 = 3`) |
| Verificar tipos dos itens | **Ninguém** | A lista aceita qualquer coisa; restrições vêm de *type hints* + `mypy` |
| `a += [x]` | `list.__iadd__` | Altera o objeto **no lugar** (afeta todas as referências) |

Como guarda referências, a lista aceita qualquer tipo. O custo: listas heterogêneas dificultam `sorted()` (comparar `int` com `str` gera `TypeError`) e usam mais memória que arrays tipados. Em análise de dados, NumPy e pandas usam estruturas **homogêneas** por esse motivo.

---

## 💻 Exemplos Práticos

### Exemplo 1: Acessar o primeiro e o último com segurança

```python
dados = []
if dados:
    print(dados[0], dados[-1])
else:
    print("lista vazia")          # lista vazia

print(["a", "b"][-1:])            # ['b']   (fatiamento não gera erro)
print([][-1:])                    # []
```

### Exemplo 2: Limpeza de dados

```python
bruto = [" 10", "20 ", "x", "30"]
numeros = [int(v) for v in bruto if v.strip().isdigit()]
print(numeros)   # [10, 20, 30]
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `lista = lista.sort()` deixar `None` | `sort()` altera no lugar e devolve `None` | `lista.sort()` ou `lista = sorted(lista)` |
| `b = a` e alterar `a` mudar `b` | As duas variáveis referenciam **a mesma lista** | `b = a.copy()` ou `list(a)` |
| `[[]] * 3` | Repete a **mesma** lista interna 3 vezes | `[[] for _ in range(3)]` |
| `frutas["pera"]` | Lista só aceita índice inteiro ou fatia | Usar `frutas.index("pera")` ou um `dict` |
| `frutas.last()`, `frutas.first()`, `frutas.get(...)` | Não existem em `list` | `frutas[-1]`, `frutas[0]` |
| `lista[0]` / `lista[-1]` em lista vazia | `IndexError` | Testar `if lista:` ou usar fatiamento |
| Remover itens durante um `for` | O índice interno é afetado | Iterar sobre uma cópia ou usar comprehension |
| `sorted(["a", 1])` | Tipos incomparáveis | Manter a lista homogênea |
| `pop()` usado como "ler último" | Também **remove** o item | Usar `lista[-1]` para só ler |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **`lista[-1]`** é o jeito idiomático de pegar o último. *Contexto:* se a lista pode estar vazia, proteja.
- **Comprehension em vez de `for` + `append`** quando for simples. *Contexto:* se ficar longa ou com muitos `if`, um `for` explícito é mais legível.
- **Listas para coleções que mudam**, tuplas para registros fixos (convenção de uso, não imposição).
- **Para muitas consultas `x in lista`**, converter para `set`. *Contexto:* para poucos itens, a diferença é irrelevante.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Algum `sort()` ou `append()` teve o retorno atribuído (ficando `None`)?
- [ ] Há cópia onde duas variáveis compartilham a mesma lista?
- [ ] Os acessos `[0]` e `[-1]` são protegidos contra lista vazia?
- [ ] A comprehension diferencia filtro (`if` no final) de transformação (`if/else` no início)?

---

## 📝 Perguntas de Fixação

**1.** Listas em Python podem armazenar de maneira sequencial qualquer tipo de objeto? (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.** A lista guarda referências, e o interpretador não verifica o tipo dos elementos.

</details>

**2.** Como recuperar o último elemento de `frutas = ["maçã", "laranja", "uva", "pera"]`?

a) `frutas["pera"]`  b) `frutas.last()`  c) `frutas[-1]` ou `frutas[4]`  d) `frutas[-1]` ou `frutas[3]`  e) `frutas.get("pera")`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `frutas[-1]` ou `frutas[3]`. `frutas[4]` gera `IndexError`.

</details>

**3.** Qual o valor de `[n**2 if n > 6 else n for n in range(10) if n % 2 == 0]`?

a) `[0, 2, 4, 6, 8]`  b) `[0, 4, 16, 36, 64]`  c) `[0, 1, 9, 25, 49]`  d) Não funciona  e) `[0, 2, 4, 6, 64]`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `[0, 2, 4, 6, 64]`. O filtro deixa os pares; só `8` é maior que 6 e vira `64`. O código é válido.

</details>

**4.** Como recuperar o primeiro elemento da mesma lista?

a) `frutas["maçã"]`  b) `frutas.get("maçã")`  c) `frutas[1]`  d) `frutas[0]`  e) `frutas.first()`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `frutas[0]`. O índice começa em zero; `frutas[1]` é o segundo.

</details>

---

## 🧠 Resumo Rápido

- Lista: ordenada, mutável, heterogênea (guarda referências).
- Primeiro: `[0]`; último: `[-1]`; fora do intervalo: `IndexError`.
- `sort()`, `append()`, `reverse()` devolvem `None`; `sorted()` devolve nova lista.
- `if/else` antes do `for` transforma; `if` depois do `for` filtra.
- `b = a` não copia: use `a.copy()`.

---

## 🔗 Referências e Próximos Passos

- Listas: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
- Próxima aula: `02-02-tuplas.md`
