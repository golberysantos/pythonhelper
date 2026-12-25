# 2.2 - Tuplas

> **Módulo:** 2 - Estruturas de Dados e Funções | **Nível:** Básico | **Tempo estimado:** 45 min
> **Pré-requisitos:** `02-01-listas.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Criar tuplas corretamente, inclusive com um único elemento.
- Explicar o que a imutabilidade da tupla garante e o que **não** garante.
- Diferenciar tuplas de listas e escolher entre elas.
- Usar desempacotamento de tuplas.

---

## 📖 Conceito e Teoria

A `tuple` é uma sequência **ordenada** e **imutável**: depois de criada, não se troca, adiciona nem remove elementos.

### Sintaxe Básica

```python
carros = ("gol", "celta", "palio")
print(carros[0])        # gol
print(carros[-1])       # palio
print(len(carros))      # 3

lat, lon = (-3.1, -60.0)   # desempacotamento
```

### Quem cria a tupla é a vírgula

```python
a = ("gol")      # str: parênteses são só agrupamento
b = ("gol",)     # tuple de 1 elemento
c = "gol",       # tuple, mesmo sem parênteses
d = ()           # tupla vazia: única exceção em que os parênteses bastam

print(type(a), type(b), type(c), type(d))
print(isinstance(a, tuple))   # False
```

### Imutabilidade

```python
carros = ("gol", "celta", "palio")

try:
    carros[0] = "fusca"
except TypeError as e:
    print(e)           # 'tuple' object does not support item assignment
```

Não existem `replace()` nem `update()` em tuplas. Para "alterar", cria-se **outra** tupla:

```python
carros = ("gol", "celta", "palio")
carros = ("fusca",) + carros[1:]
print(carros)          # ('fusca', 'celta', 'palio')
```

O nome `carros` passa a apontar para um novo objeto; a tupla original não foi modificada.

### Tuplas × listas

| Característica | `list` | `tuple` |
|----------------|--------|---------|
| Mutável | sim | **não** |
| Sintaxe | `[ ]` | `( )` / vírgula |
| Pode ser chave de `dict` / item de `set` | não | sim, se todos os elementos forem *hashable* |
| Alocação | array dinâmico | tamanho fixo (costuma ser mais compacta) |
| Uso convencional | coleção que muda | registro de tamanho fixo (`(lat, lon)`) |

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Decidir se é tupla | *Parser* | A **vírgula** cria a tupla; parênteses só agrupam |
| Atribuição por índice | Interpretador | Procura `__setitem__`, que `tuple` não tem, e levanta `TypeError` |
| Guardar elementos | CPython | Cada posição guarda uma **referência**; a tupla "congela" **quais** objetos referencia, e não o **conteúdo** deles |
| `hash(tupla)` | CPython | Só funciona se **todos** os elementos forem *hashable* |

### Imutável não é "conteúdo imutável"

```python
t = ([1, 2], "a")
t[0].append(3)      # funciona: a lista interna é mutável
print(t)            # ([1, 2, 3], 'a')

try:
    t[0] = [9]      # trocar a referência não funciona
except TypeError as e:
    print("TypeError")

try:
    hash(t)
except TypeError as e:
    print(e)        # unhashable type: 'list'
```

Por isso a afirmação "tuplas armazenam **somente** objetos imutáveis" é **falsa**.

---

## 💻 Exemplos Práticos

### Exemplo 1: Retorno múltiplo de função

```python
def limites(valores):
    return min(valores), max(valores)    # empacota em tupla

menor, maior = limites([3, 9, 1])
print(menor, maior)   # 1 9
```

### Exemplo 2: Tupla como chave de dicionário

```python
temperaturas = {(-3.1, -60.0): 31, (-23.5, -46.6): 24}   # (lat, lon) -> °C
print(temperaturas[(-3.1, -60.0)])   # 31
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `("gol")` não ser tupla | Falta a vírgula | `("gol",)` |
| `(5)` passado onde se espera `(5,)` | Vira `int` | Conferir a vírgula; o erro costuma aparecer em outra linha |
| Tentar `t[0] = x` | Tupla não implementa `__setitem__` | Criar nova tupla ou converter: `list(t)` |
| Achar que o conteúdo nunca muda | A imutabilidade é das **referências** | Evitar elementos mutáveis quando precisar de dado fixo |
| Tupla com lista como chave de `dict` | Não é *hashable* | Usar só elementos imutáveis |
| `t[0] += [4]` | Levanta `TypeError`, mas **altera** a lista interna antes | Evitar mutáveis dentro de tuplas |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Tupla para registros de tamanho fixo e lista para coleções que mudam.** É convenção de uso, e não regra da linguagem.
- **Para muitos campos**, prefira `namedtuple` ou `dataclass` à tupla posicional (mais legível).
- **Desempacotamento** deixa o código claro (`a, b = b, a` troca valores).

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Alguma "tupla" de um elemento está sem a vírgula?
- [ ] Há tentativa de alterar tupla por índice?
- [ ] Uma tupla com lista dentro está sendo usada como chave?
- [ ] `shape` ou listas de colunas passados como tupla/lista corretamente?

---

## 📝 Perguntas de Fixação

**1.** `carros = ("gol")` e `print(isinstance(carros, tuple))`. Qual o retorno? a) `False` b) `True`

<details>
<summary>Ver resposta</summary>

**Resposta: a) `False`.** A vírgula cria a tupla; `("gol")` é uma `str`.

</details>

**2.** Em `carros = ("gol", "celta", "palio",)`, como alterar o primeiro elemento?

a) `carros.replace(0, "fusca")`  b) `carros[1] = "fusca"`  c) Não é possível alterar os valores da tupla  d) `carros.update(0, "fusca")`  e) `carros[0] = "fusca"`

<details>
<summary>Ver resposta</summary>

**Resposta: c).** Tuplas são imutáveis. É possível criar uma **nova** tupla com o valor trocado.

</details>

**3.** Tuplas podem armazenar somente objetos imutáveis. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.** A tupla "congela" as referências, e não o conteúdo de objetos mutáveis.

</details>

**4.** Qual a principal diferença entre tuplas e listas?

a) Nenhuma das alternativas  b) Não há diferenças  c) Listas são imutáveis e tuplas mutáveis  d) Tuplas são mutáveis e listas imutáveis  e) Tuplas são imutáveis e listas mutáveis

<details>
<summary>Ver resposta</summary>

**Resposta: e).**

</details>

---

## 🧠 Resumo Rápido

- A **vírgula** cria a tupla: `("gol",)`.
- Tupla é imutável quanto às **referências**; elementos mutáveis podem mudar.
- Não serve como chave de `dict` se contiver itens mutáveis.
- "Alterar" = criar outra tupla.
- Retorno múltiplo de função é uma tupla.

---

## 🔗 Referências e Próximos Passos

- Tuplas e sequências: https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
- Próxima aula: `02-03-conjuntos-sets.md`
