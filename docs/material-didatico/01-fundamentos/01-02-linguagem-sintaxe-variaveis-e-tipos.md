# 1.2 - Linguagem, Sintaxe, Variáveis e Tipos

> **Módulo:** 1 - Fundamentos | **Nível:** Básico | **Tempo estimado:** 1h30
> **Pré-requisitos:** `01-01-ambiente-e-primeiros-passos.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Criar variáveis sem declarar tipo e explicar a tipagem dinâmica.
- Identificar `int`, `float`, `bool` e `str` e seus comportamentos.
- Ler dados com `input()` e converter para o tipo necessário.
- Tratar erros de conversão com `try/except ValueError`.
- Evitar armadilhas de precisão numérica.

---

## 📖 Conceito e Teoria

### Variáveis e tipagem dinâmica

Em Python, **não se declara o tipo**: uma variável nasce na primeira atribuição e passa a apontar para um objeto. É o **objeto** que carrega o tipo (tipagem dinâmica), e o mesmo nome pode apontar depois para outro tipo.

```python
limite_saque = 1000        # int
limite_saque = 1000.0      # agora float: o nome aponta para outro objeto
print(type(limite_saque))  # <class 'float'>
```

`float limite_saque = 1000` é sintaxe de linguagem tipada e gera `SyntaxError`. Para documentar o tipo, use *type hints*: `limite_saque: float = 1000` (não verificado em runtime).

### Por que existem tipos?

Os tipos definem as **características e os comportamentos** de um valor: o conjunto de valores possíveis, as operações permitidas e a forma como os operadores agem.

```python
print(2 + 3)        # 5       (int + int soma)
print("2" + "3")    # 23      (str + str concatena)
# "a" + 1           # TypeError: não há operação definida entre str e int
```

Os tipos **não** definem o tempo de execução do programa (isso depende de algoritmo, hardware e implementação), embora possam influenciar o desempenho.

### Tipos básicos

| Tipo | Classe | Exemplo | Observação |
|------|--------|---------|------------|
| Inteiro | `int` | `42` | Precisão **arbitrária** |
| Ponto flutuante | `float` | `3.14` | IEEE 754 de 64 bits |
| Booleano | `bool` | `True`, `False` | Subclasse de `int` |
| Texto | `str` | `"abc"` | Sequência imutável de caracteres Unicode |

Não existem `integer`, `double`, `boolean`, `string` nem `char` como tipos em Python. Um caractere isolado é uma `str` de tamanho 1.

```python
print(type(10), type(3.14), type(True), type("abc"))
print(2 ** 1000 > 10 ** 300)   # True: int não estoura
print(True + True)             # 2: bool é int
print(isinstance(True, int))   # True
```

### `input()` e conversão de tipos

`input()` lê uma linha do teclado e devolve **sempre `str`**, sem o `\n` final.

```python
texto = "10"             # o que input() devolveria ao digitar 10
numero = int(texto)      # converter antes de calcular
print(numero + 5)        # 15
```

| Conversão | Resultado |
|-----------|-----------|
| `int("10")` | `10` |
| `float("3.14")` | `3.14` |
| `float("1e3")` | `1000.0` |
| `float("nan")` / `float("inf")` | valores especiais válidos |
| `float("a")` | `ValueError` |
| `int("3.5")` | `ValueError` (use `int(float("3.5"))`) |

`float("a")` **não** converte caractere em código. Ele faz *parsing* de texto numérico. Quem converte caractere em código é `ord("a")` (`97`).

```python
def ler_float(texto):
    try:
        return float(texto)
    except ValueError:
        return None

print(ler_float("3.5"), ler_float("a"))   # 3.5 None
```

### Divisão inteira (`//`)

`5 // 2` resulta em `2`, e `5 / 2` em `2.5`. As regras completas (piso, negativos, precedência) estão em `01-04-operadores.md`.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Criar a variável | Interpretador | A atribuição associa o **nome** a um objeto no namespace |
| Definir o tipo | O **objeto** | Cada objeto carrega seu tipo; o nome não tem tipo |
| Escolher a operação de `+` | Interpretador | Consulta o tipo do objeto (`__add__`); sem operação definida, `TypeError` |
| `input()` | Função embutida | Lê `sys.stdin` até o `Enter` e devolve `str` |
| `float("a")` | Construtor `float` | Tenta interpretar o texto como número; falha com `ValueError` |
| Tratar o erro | O programador | `try/except ValueError`; senão o interpretador encerra e mostra o *traceback* |
| Verificar tipos antes de rodar | Ferramentas (`mypy`, `pyright`) | Usam *type hints*; não há checagem em runtime |

---

## 💻 Exemplos Práticos

### Exemplo 1: Validar uma entrada numérica

```python
def converter_saque(texto):
    try:
        valor = float(texto)
    except ValueError:
        return "Valor inválido"
    return valor if valor > 0 else "Informe um valor positivo"

print(converter_saque("250"))    # 250.0
print(converter_saque("abc"))    # Valor inválido
print(converter_saque("-5"))     # Informe um valor positivo
```

### Exemplo 2: Precisão em valores monetários

```python
from decimal import Decimal

print(0.1 + 0.2)                                    # 0.30000000000000004
print(0.1 + 0.2 == 0.3)                             # False
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))   # True
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `input()` somando como texto (`"10" + "5"` → `"105"`) | `input()` devolve `str` | `int(input(...))` ou `float(input(...))` |
| `float("a")` / `int("a")` quebrando o programa | Texto não numérico → `ValueError` | `try/except ValueError` |
| Esperar `float("a")` = `97.0` | `float()` não consulta tabela de caracteres | Usar `ord("a")` se for o caso |
| Usar `raw_input` | Existia no Python 2 | No Python 3, `input()` faz o papel |
| Usar `integer`, `double`, `string` | Vocabulário de outras linguagens | `int`, `float`, `str` |
| `0.1 + 0.2 == 0.3` ser `False` | Binário não representa exatamente certas frações decimais | `math.isclose` ou `Decimal` |
| `float limite = 1000` | Sintaxe tipada | `limite = 1000` ou `limite: float = 1000` |
| `True + True` dar `2` | `bool` é subclasse de `int` | Ter ciência ao somar booleanos (útil para contar `True`) |
| `Decimal(0.1)` | Constrói a partir do `float` já impreciso | `Decimal("0.1")` (a partir de `str`) |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Valide e converta no ponto de entrada** (leitura de usuário, arquivo, API) e trabalhe com tipos corretos depois.
- **`Decimal` para dinheiro.** *Contexto:* em estatística e ciência de dados, `float` é o padrão e a imprecisão costuma ser aceitável (compare com `math.isclose`).
- **Type hints** em funções públicas ajudam a leitura e as ferramentas. *Contexto:* em scripts curtos, podem ser excesso.
- **`input()` e testes:** em testes automatizados, use *mock* (`unittest.mock.patch("builtins.input")`) em vez de depender do teclado.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Todo valor lido com `input()` ou de CSV é convertido antes do cálculo?
- [ ] Há `try/except ValueError` na conversão de dados sujos?
- [ ] Valores monetários usam `float`? Avalie `Decimal`.
- [ ] Os tipos esperados estão documentados (type hints) onde importa?
- [ ] O código usa nomes de tipos de outras linguagens (`double`, `string`)?

---

## 📝 Perguntas de Fixação

**1.** `float("a")` exibe qual valor para o usuário?

a) Nenhuma das alternativas.
b) `a.a`
c) `a`
d) `97.0`, que é o valor de 'a' na tabela ASCII.
e) O programa retorna um erro. Não é possível converter a para um número float.

<details>
<summary>Ver resposta</summary>

**Resposta: e)**

**Por quê:** `float()` faz *parsing* de texto numérico e levanta `ValueError: could not convert string to float: 'a'`. `97.0` seria `float(ord("a"))`.

</details>

**2.** Qual a função usada para ler valores do teclado em Python 3?

a) `get_input`  b) Nenhuma das alternativas  c) `read_input`  d) `input`  e) `raw_input`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `input`. `raw_input` é do Python 2.

</details>

**3.** Por que usamos tipos de dados?

a) Para deixar o programa visualmente mais bonito.
b) Definem o tempo de execução de um programa.
c) Definem as características e comportamentos de um valor.
d) Nenhuma das alternativas.
e) Não servem para nada.

<details>
<summary>Ver resposta</summary>

**Resposta: c).** b) é a mais tentadora: tipos podem **influenciar** o desempenho, mas não o **definem**.

</details>

**4.** Quais classes representam valores booleanos e cadeias de caracteres, respectivamente?

a) `boolean` e `char`  b) `bool` e `str`  c) Nenhuma das alternativas  d) `bool` e `string`  e) `boolean` e `string`

<details>
<summary>Ver resposta</summary>

**Resposta: b)** `bool` e `str`.

</details>

**5.** Quais classes representam números inteiros e ponto flutuante, respectivamente?

a) `integer` e `float`  b) Nenhuma das alternativas  c) `int` e `float`  d) `integer` e `double`  e) `int` e `double`

<details>
<summary>Ver resposta</summary>

**Resposta: c)** `int` e `float`. Internamente o `float` usa o `double` do C, mas o nome exposto é `float`.

</details>

---

## 🧠 Resumo Rápido

- Variável nasce na atribuição; o **objeto** carrega o tipo.
- `int` (precisão arbitrária), `float` (IEEE 754), `bool` (subclasse de `int`), `str`.
- `input()` devolve **sempre `str`**: converta.
- `float("a")` → `ValueError`; trate com `try/except`.
- Não existem `integer`, `double`, `boolean`, `string`, `char`.
- Para dinheiro, `Decimal`.

---

## 🔗 Referências e Próximos Passos

- Tipos embutidos: https://docs.python.org/3/library/stdtypes.html
- Limitações do ponto flutuante: https://docs.python.org/3/tutorial/floatingpoint.html
- Próxima aula: `01-03-convencoes-de-nomenclatura-pep8.md`
