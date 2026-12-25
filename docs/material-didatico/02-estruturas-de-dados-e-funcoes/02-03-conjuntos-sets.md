# 2.3 - Conjuntos (sets)

> **Módulo:** 2 - Estruturas de Dados e Funções | **Nível:** Básico | **Tempo estimado:** 45 min
> **Pré-requisitos:** `02-02-tuplas.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Criar conjuntos e explicar por que não admitem elementos repetidos.
- Adicionar e remover elementos escolhendo o método adequado.
- Acessar valores sem indexação.
- Usar operações de conjuntos para obter valores únicos e comparar coleções.

---

## 📖 Conceito e Teoria

O `set` é uma coleção **sem elementos repetidos**, **sem ordem garantida** e **mutável**, que modela o conceito matemático de conjunto.

### Sintaxe Básica

```python
cores = {"azul", "verde", "azul"}
print(cores)                   # {'azul', 'verde'} (ordem não garantida)

unicos = set([1, 2, 2, 3, 3])
print(unicos)                  # {1, 2, 3}

vazio = set()                  # {} cria um DICT vazio, e não um set
print(type({}), type(vazio))
```

### Adicionar elementos

```python
s = {"azul"}
s.add("verde")          # um elemento; sem efeito se já existir
s.update([4, 5, 6])     # vários elementos (aceita qualquer iterável)
print(s.add("x"))       # None: add altera no lugar
```

`s.add("abc")` insere a string inteira; `s.update("abc")` insere `a`, `b` e `c` separadamente (a string é iterável).

### Remover elementos

| Método | Se o item **existe** | Se **não** existe |
|--------|----------------------|-------------------|
| `remove(x)` | remove | `KeyError` |
| `discard(x)` | remove | **não faz nada** |
| `pop()` | remove e devolve um elemento **arbitrário** | `KeyError` se vazio |
| `clear()` | esvazia o conjunto | |

`delete` e `purge` não existem em `set`. O `del` é uma **instrução**, e não um método do conjunto.

### Sem indexação nem fatiamento

```python
s = {10, 20, 30}
# s[0]        # TypeError: 'set' object is not subscriptable
for item in s:             # iterar funciona
    pass
print(20 in s)             # True: teste de pertencimento
lista = sorted(s)          # lista ordenada: permite indexar
print(lista[0])            # 10
```

### Operações entre conjuntos

```python
a = {1, 2, 3}
b = {3, 4}
print(a | b)    # {1, 2, 3, 4}  união
print(a & b)    # {3}           interseção
print(a - b)    # {1, 2}        diferença
print(a ^ b)    # {1, 2, 4}     diferença simétrica
```

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Inserir | CPython (tabela hash) | Calcula `hash(item)`; em colisão, compara com `==`; se já existe, **ignora** |
| Buscar `x in s` | Tabela hash | Custo médio O(1) (em lista é O(n)) |
| Exigir elementos *hashable* | CPython | `{[1, 2]}` gera `TypeError: unhashable type: 'list'` |
| Ordem de iteração | Posição na tabela | **Não** é a de inserção |
| Garantir quais são os "mesmos" | `hash` + `==` | Não a identidade |

Por usar `hash`, `{1, 1.0, True}` resulta em `{1}`: os três são iguais e têm o mesmo hash. O hash de `str` é randomizado por execução (`PYTHONHASHSEED`), então a ordem pode variar entre execuções.

---

## 💻 Exemplos Práticos

### Exemplo 1: Valores únicos de uma coluna

```python
estados = ["SP", "RJ", "SP", "MG", "RJ"]
print(sorted(set(estados)))     # ['MG', 'RJ', 'SP']
print(len(set(estados)))        # 3
```

### Exemplo 2: Remover duplicatas preservando a ordem

```python
valores = [3, 1, 3, 2, 1]
print(list(dict.fromkeys(valores)))   # [3, 1, 2]
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `{}` para conjunto vazio | Cria um `dict` | `set()` |
| `s[0]` | Sem indexação | `sorted(s)[0]` ou iterar |
| `s.append(x)`, `s.insert(x)` | Não existem em `set` | `s.add(x)` |
| `s = s.add(x)` | `add` devolve `None` | Só `s.add(x)` |
| `s.remove(x)` com `x` ausente | `KeyError` | `discard(x)` |
| `s.add([1, 2])` | Lista não é *hashable* | Usar tupla |
| Depender da ordem do `set` | Ordem não garantida e pode variar | `sorted(...)` |
| `set(lista)` para deduplicar mantendo a ordem | Perde a ordem | `list(dict.fromkeys(lista))` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **`set` para pertencimento em larga escala.** *Contexto:* para poucos itens, uma lista é suficiente.
- **`discard` quando a ausência é aceitável; `remove` quando ela indica erro** que deve aparecer.
- **Para ler os valores, a conversão para lista não é obrigatória:** dá para iterar, usar `in`, `min()`, `max()`, `sum()`. Converta só para acessar **por posição**.
- **`frozenset`** é a versão imutável (e *hashable*), útil como chave de dicionário.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Algum `{}` foi usado achando que cria conjunto vazio?
- [ ] O resultado depende da ordem de um `set`? Falta `sorted()`?
- [ ] Há `remove` onde `discard` seria mais seguro (ou o contrário)?
- [ ] Um `in` em lista grande dentro de laço poderia ser um `set`?

---

## 📝 Perguntas de Fixação

**1.** Um conjunto em Python é uma coleção que não possui objetos repetidos. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

</details>

**2.** Qual método adiciona valores em um conjunto?

a) `new`  b) `insert`  c) `create`  d) `add`  e) `append`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `add`. `insert` e `append` são de `list`.

</details>

**3.** Conjuntos não suportam indexação nem fatiamento; para acessar os valores é necessário converter para lista. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro** (resposta esperada).

**Rigor técnico:** a conversão só é necessária para acesso **por posição**; é possível iterar e testar pertencimento diretamente.

</details>

**4.** Quais 3 métodos removem elementos de um conjunto?

a) `pop`, `purge` e `del`  b) `del`, `delete` e `remove`  c) `pop`, `remove` e `discard`  d) `delete`, `purge` e `discard`  e) `del`, `remove` e `purge`

<details>
<summary>Ver resposta</summary>

**Resposta: c)** `pop`, `remove` e `discard`.

</details>

---

## 🧠 Resumo Rápido

- `set`: sem repetidos, sem ordem, mutável; elementos devem ser *hashable*.
- `{}` é `dict`; conjunto vazio é `set()`.
- `add` (um), `update` (vários); `remove` (erro se ausente), `discard` (silencioso), `pop` (arbitrário).
- Sem índice nem fatia; use `sorted()` para ter ordem.
- `set(lista)` dá valores únicos, mas perde a ordem.

---

## 🔗 Referências e Próximos Passos

- Conjuntos: https://docs.python.org/3/tutorial/datastructures.html#sets
- Próxima aula: `02-04-dicionarios.md`
