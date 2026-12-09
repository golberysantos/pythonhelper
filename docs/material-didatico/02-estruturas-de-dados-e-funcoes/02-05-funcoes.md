# 2.5 - Funções

> **Módulo:** 2 - Estruturas de Dados e Funções | **Nível:** Intermediário | **Tempo estimado:** 1h30
> **Pré-requisitos:** `02-04-dicionarios.md`
> **Versão do Python considerada:** 3.8+ (parâmetro `/`) | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Definir funções com `def`, `return` e parâmetros com valor padrão.
- Interpretar `*`, `/`, `*args` e `**kwargs` em assinaturas.
- Explicar escopo (LEGB) e quando `global` é necessário.
- Tratar funções como objetos (atribuir, passar e retornar).

---

## 📖 Conceito e Teoria

### Definição

```python
def somar(a, b):
    return a + b

print(somar(2, 3))   # 5
```

- `def` + nome + parâmetros + `:` e corpo **indentado**.
- O corpo só roda quando a função é **chamada**.
- Sem `return`, devolve `None`.
- **Parâmetros** estão na definição (`a`, `b`); **argumentos** estão na chamada (`2`, `3`).

### Retornar mais de um valor

```python
def estatisticas(valores):
    return min(valores), max(valores), sum(valores) / len(valores)

minimo, maximo, media = estatisticas([3, 5, 10])
print(minimo, maximo, media)            # 3 10 6.0
print(type(estatisticas([1])))          # <class 'tuple'>
```

Tecnicamente a função devolve **um** objeto (uma tupla), que pode ser desempacotado. Número de variáveis diferente do de valores gera `ValueError`.

### Tipos de parâmetro

```python
def f(a, /, b, *, c):
    return a, b, c

print(f(1, 2, c=3))        # a só posição; b posição ou nome; c só nome
print(f(1, b=2, c=3))
# f(a=1, b=2, c=3)         # TypeError: a é positional-only
# f(1, 2, 3)               # TypeError: c é keyword-only
```

| Marca | Efeito |
|-------|--------|
| Antes de `/` | só por **posição** (3.8+) |
| Entre `/` e `*` | posição **ou** nome |
| Depois de `*` | só por **nome** (*keyword-only*) |

Em `def criar_carro(*, modelo, ano, ...)`, só se chama com nomes: `criar_carro(modelo="Palio", ano=1999, ...)`. Em `def criar_carro(modelo, ano, placa, /, marca, ...)`, os três primeiros vão por posição: `criar_carro("Palio", 1999, "ABC-1234", marca="Fiat", ...)`.

### `*args` e `**kwargs`

```python
def funcao(*args, **kw):
    return args, kw

print(funcao("python", 2022, curso="dio"))
# (('python', 2022), {'curso': 'dio'})
```

`args` é uma **tupla** (posicionais excedentes); `kw` é um **dict** (nomeados excedentes). Os nomes são convenção; o que vale são os asteriscos. Na chamada, funcionam para desempacotar: `funcao(*lista, **dicionario)`.

### Funções são objetos de primeira classe

```python
def dobro(x):
    return x * 2

f = dobro                          # referência (sem parênteses)
print(f(4))                        # 8
print(list(map(dobro, [1, 2, 3]))) # [2, 4, 6]

def multiplicador(n):
    def interna(x):
        return x * n
    return interna                 # retorna uma função (closure)

triplo = multiplicador(3)
print(triplo(5))                   # 15
```

`f = dobro` guarda a função; `f = dobro(4)` guarda o **resultado** da chamada.

### Escopo e `global`

```python
saldo = 500

def mostrar():
    print(saldo)          # LEITURA: funciona sem global

def depositar(valor):
    global saldo          # necessário para REATRIBUIR
    saldo += valor

depositar(100)
mostrar()                 # 600
```

Sem o `global` em `depositar`, `saldo += valor` gera `UnboundLocalError`: a atribuição torna o nome **local**.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Executar `def` | Interpretador | Cria um objeto função e associa o **nome** a ele; o corpo não executa |
| Chamar `f(1, 2)` | Interpretador | Associa argumentos a parâmetros e executa o corpo |
| Distinguir `*` e `/` | *Parser* + chamada | Valida posição/nome; erro de uso gera `TypeError` |
| Decidir se um nome é local ou global | **Compilador** do CPython | Se há atribuição no corpo, o nome é local (salvo `global`) |
| Resolver nomes | Interpretador | Regra **LEGB**: Local, Enclosing, Global, Built-in |
| Empacotar `*args`/`**kw` | Interpretador | Cria tupla e dict com os excedentes |

---

## 💻 Exemplos Práticos

### Exemplo 1: Função repassadora

```python
def ler(caminho, *args, **kwargs):
    print(f"lendo {caminho} com {args} e {kwargs}")

ler("dados.csv", ",", encoding="utf-8")
# lendo dados.csv com (',',) e {'encoding': 'utf-8'}
```

### Exemplo 2: Evitar `global` com `return`

```python
def depositar(saldo, valor):
    return saldo + valor

saldo = 500
saldo = depositar(saldo, 100)
print(saldo)   # 600
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `function f() {}` / `func f()` / chaves | Sintaxe de outras linguagens (`SyntaxError`) | `def f():` |
| Esquecer o `return` | A função devolve `None` | Conferir o retorno |
| `map(dobro(), ...)`, `df.apply(dobro(2))` | Passa o **resultado** em vez da função | Sem parênteses: `map(dobro, ...)` |
| `saldo += valor` sem `global` | O nome vira local → `UnboundLocalError` | Passar por argumento e usar `return` |
| `args` ser lista | É **tupla** | Converter com `list(args)` se precisar |
| Passar tudo por posição a função com `*` | Parâmetros *keyword-only* | Usar `nome=valor` |
| **Valor padrão mutável** (`def f(x, lst=[])`) | O padrão é criado **uma vez** e compartilhado | `def f(x, lst=None): lst = [] if lst is None else lst` |
| Desempacotar quantidade errada | Tupla com outro tamanho | Conferir a quantidade |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Evitar `global`:** dificulta testes e rastreio. *Contexto:* constantes em MAIÚSCULAS no módulo são aceitáveis.
- **Para ler** uma global, o `global` **não é necessário**; só para **reatribuir**. Objetos mutáveis globais podem ser alterados sem ele (`lista.append(1)`).
- **`*` (keyword-only)** em funções com muitos parâmetros do mesmo tipo evita trocar a ordem. *Contexto:* em funções de 1 ou 2 parâmetros, é exagero.
- **`/` (positional-only)** permite renomear parâmetros sem quebrar quem chama.
- **Muitos valores de retorno:** prefira `dict`, `namedtuple` ou `dataclass` a uma tupla longa.
- **Type hints** (`def somar(a: int, b: int) -> int`) documentam, mas **não** são verificados em runtime.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Alguma função usa `global` onde `return` bastaria?
- [ ] Há valor padrão mutável (`[]`, `{}`) em parâmetros?
- [ ] Funções passadas como argumento estão **sem** parênteses?
- [ ] Parâmetros *keyword-only* estão sendo chamados por nome?
- [ ] Toda função que deveria devolver algo tem `return`?

---

## 📝 Perguntas de Fixação

**1.** Como declarar uma função que recebe 2 argumentos?

a) `def minha_funcao(a, b) {}`  b) `function minha_funcao(a, b):`  c) `func minha_funcao(a, b) {}`  d) `def minha_funcao(a, b):`  e) `func minha_funcao(a, b):`

<details>
<summary>Ver resposta</summary>

**Resposta: d).**

</details>

**2.** Funções em Python podem retornar mais de um valor. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.** Retornam uma tupla, que pode ser desempacotada.

</details>

**3.** Forma correta de chamar `def criar_carro(*, modelo, ano, placa, marca, motor, combustivel)`?

a) `criar_carro(modelo="Palio", ano=1999, placa="ABC-1234", marca="Fiat", motor="1.0", combustivel="Gasolina")`
b) `criar_carro("Palio", 1999, "ABC-1234", marca="Fiat", motor="1.0", combustivel="Gasolina")`

<details>
<summary>Ver resposta</summary>

**Resposta: a).** Após o `*`, tudo é *keyword-only*.

</details>

**4.** Forma correta de chamar `def criar_carro(modelo, ano, placa, /, marca, motor, combustivel)`? (mesmas alternativas)

<details>
<summary>Ver resposta</summary>

**Resposta: b).** Antes da `/`, só por posição.

</details>

**5.** Em `def funcao(*args, **kw)`, qual o valor de `args` e `kw` em `funcao("python", 2022, curso="dio")`?

a) `args = ["python", 2022]`, `kw = {"curso": "dio"}`
b) `args = ["python", 2022, "curso", "dio"]`, `kw = {}`
c) Erro de execução
d) `args = []`, `kw = {"python": 2022, "curso": "dio"}`
e) `args = ("python", 2022)`, `kw = {"curso": "dio"}`

<details>
<summary>Ver resposta</summary>

**Resposta: e).** `args` é **tupla**, e não lista.

</details>

**6.** Em Python podemos atribuir funções a variáveis, passá-las como parâmetro e usá-las como retorno. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.** Funções são objetos de primeira classe.

</details>

**7.** É possível usar variáveis globais no escopo da função sem recebê-las por argumento?

a) Não, Python não permite usar variáveis fora do escopo da função
b) Sim, utilizando a palavra reservada `global`

<details>
<summary>Ver resposta</summary>

**Resposta: b)** (resposta esperada).

**Rigor técnico:** para **ler**, `global` não é necessário; ele só é exigido para **reatribuir**.

</details>

---

## 🧠 Resumo Rápido

- `def nome(parametros):` + corpo indentado; sem `return`, devolve `None`.
- Vários valores no `return` formam uma **tupla**.
- Antes de `/`: só posição. Depois de `*`: só nome.
- `*args` = tupla; `**kw` = dict.
- Funções são objetos: `f = dobro` ≠ `f = dobro(4)`.
- Ler global: livre. Reatribuir: `global`, mas prefira `return`.

---

## 🔗 Referências e Próximos Passos

- Definindo funções: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
- PEP 570 (positional-only): https://peps.python.org/pep-0570/
- Próxima aula: `02-06-colecoes-avancadas-e-biblioteca-padrao.md`
