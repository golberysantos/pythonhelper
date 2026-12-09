# 2.4 - Dicionários

> **Módulo:** 2 - Estruturas de Dados e Funções | **Nível:** Básico | **Tempo estimado:** 1h
> **Pré-requisitos:** `02-03-conjuntos-sets.md`
> **Versão do Python considerada:** 3.9+ (operador `|`); ordem de inserção garantida desde 3.7 | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Criar dicionários e acessar valores **por chave**.
- Escolher entre `d["chave"]` e `d.get("chave")`.
- Alterar, adicionar, remover e percorrer pares chave/valor.
- Explicar por que dicionário não é acessado por índice.

---

## 📖 Conceito e Teoria

O `dict` é um **mapeamento**: associa **chaves** únicas a **valores**. Usa chaves `{ }` e pares `chave: valor` separados por vírgula.

### Sintaxe Básica

```python
carro = {"marca": "Fiat", "modelo": "palio", "placa": "ABD-9826"}

print(carro["modelo"])          # palio
carro["modelo"] = "uno"         # altera (chave existe)
carro["motor"] = "1.0"          # cria (chave nova)
del carro["placa"]              # remove
print(carro)
```

### `[]` × `get()`

```python
contatos = {"idioma": "pt_br", "pais": "Brasil"}

print(contatos["pais"])                    # Brasil
# contatos["cidade"]                       # KeyError
print(contatos.get("cidade"))              # None
print(contatos.get("cidade", "n/d"))       # n/d (valor padrão)
```

| | `d["x"]` | `d.get("x")` |
|---|----------|--------------|
| Chave ausente | `KeyError` | `None` (ou o padrão informado) |
| Quando usar | a ausência é um **erro** que deve aparecer | dados incompletos (JSON, CSV) |

O `get()` **não cria** a chave. E devolve `None` tanto para chave ausente quanto para chave com valor `None`; se a diferença importar, use `"x" in d`.

### Acesso por chave, não por posição

```python
d = {"a": 10, "b": 20}
# d[0]          # KeyError: 0 (procura a CHAVE 0)
print(list(d.values())[0])   # 10 (converter para acessar por posição)
```

Não funcionam: `contatos.pais` (`AttributeError`), `contatos.get("Brasil")` (procura chave, devolve `None`) nem `contatos[1]` (`KeyError`).

### Métodos e iteração

```python
d = {"a": 1, "b": 2}
print(d.keys(), d.values(), d.items())

for chave, valor in d.items():
    print(chave, valor)

print("a" in d)                 # True: testa CHAVES
d.update({"c": 3})
print(d.pop("a"))               # 1
print(d.setdefault("z", 0))     # 0 (cria se não existir)

dobro = {k: v * 2 for k, v in d.items()}   # dict comprehension
print(dobro)

print({"x": 1} | {"y": 2})      # {'x': 1, 'y': 2} (Python 3.9+)
```

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Inserir/buscar | CPython (tabela hash) | Calcula `hash(chave)`, localiza a entrada e confere com `==`: custo médio O(1) |
| `d[k]` | `dict.__getitem__` | `KeyError` se ausente |
| `d[k] = v` | `dict.__setitem__` | Cria ou sobrescreve |
| Exigir chaves *hashable* | CPython | `{[1, 2]: "x"}` gera `TypeError: unhashable type: 'list'` |
| Ordem | Linguagem (3.7+) | Preserva a ordem de **inserção** |

Chaves são **únicas** (repetir sobrescreve o valor) e *hashable* (`str`, `int`, tuplas de imutáveis). Os valores podem ser de qualquer tipo.

---

## 💻 Exemplos Práticos

### Exemplo 1: Registro com campo ausente

```python
registro = {"nome": "Ana", "idade": 30}
cidade = registro.get("cidade", "não informada")
print(cidade)   # não informada
```

### Exemplo 2: Contagem de ocorrências

```python
estados = ["SP", "RJ", "SP", "MG", "SP"]
contagem = {}
for e in estados:
    contagem[e] = contagem.get(e, 0) + 1
print(contagem)   # {'SP': 3, 'RJ': 1, 'MG': 1}
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `KeyError` ao ler | Chave inexistente | `get()` ou `in` |
| Chamar o acesso de "índice" | `d[x]` é por **chave**, e não por posição | Usar o termo *chave* |
| `d.get("Brasil")` buscando o valor | `get` procura **chaves** | Buscar pelo valor: `"Brasil" in d.values()` |
| `d.pais` | Chaves não são atributos | `d["pais"]` |
| `{}` achando que é conjunto | Cria `dict` | `set()` |
| `get()` ambíguo com valor `None` | Não distingue ausente de `None` | `"x" in d` |
| Chave mutável (lista) | Não *hashable* | Usar tupla |
| `d["x"]` dentro de `if "x" in d` repetido em laços | Verboso | `get()` com padrão ou `setdefault` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **`get()` com padrão para dados externos**; `[]` quando a chave **deve** existir (falhar alto é desejável).
- **Acesso por posição não é o propósito do dict.** Se a posição importa, considere lista de tuplas.
- **Para muitos campos fixos**, `dataclass` ou `namedtuple` dão atributos nomeados e validação mais clara.
- **`collections.Counter` e `defaultdict`** simplificam contagem e agrupamento (próximos módulos).

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Leituras de JSON/CSV usam `get()` ou tratam `KeyError`?
- [ ] Há uso de `d[0]` achando que é posição?
- [ ] `in` está sendo usado para testar valores (deveria ser `in d.values()`)?
- [ ] As chaves são realmente *hashable*?

---

## 📝 Perguntas de Fixação

**1.** Um dicionário é definido com chaves `{ }`, contendo pares chave e valor separados por dois pontos (`:`). (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.** Descreve o literal; também há `dict(...)` e *dict comprehension*.

</details>

**2.** Dado `contatos = {"idioma": "pt_br", "pais": "Brasil"}`, como recuperar o país?

a) `contatos.get(1)`  b) `contatos.get("Brasil")`  c) `contatos.pais`  d) `contatos[1]`  e) `contatos["pais"]`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `contatos["pais"]`.

</details>

**3.** Em `carro = {"marca": "Fiat", "modelo": "palio", "placa": "ABD-9826"}`, qual o retorno de `carro.get("motor")`?

a) `KeyError`  b) `IndexError`  c) `NotFoundError`  d) `""`  e) `None`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `None`. `KeyError` seria de `carro["motor"]`.

</details>

**4.** Os dados de um dicionário são acessados e modificados através de índices. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.** São acessados por **chaves**.

</details>

---

## 🧠 Resumo Rápido

- `dict`: chave única *hashable* → valor.
- `d["x"]` falha com `KeyError`; `d.get("x")` devolve `None`/padrão.
- Acesso por **chave**, e não por índice.
- `in` testa chaves; `.values()` para valores.
- Ordem de inserção preservada desde 3.7.

---

## 🔗 Referências e Próximos Passos

- Dicionários: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
- Próxima aula: `02-05-funcoes.md`
