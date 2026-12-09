# 1.5 - Estruturas Condicionais e de Repetição

> **Módulo:** 1 - Fundamentos | **Nível:** Básico | **Tempo estimado:** 1h30
> **Pré-requisitos:** `01-04-operadores.md`
> **Versão do Python considerada:** 3.10+ (`match/case`); o restante vale para 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Explicar por que a indentação faz parte da sintaxe do Python.
- Escrever decisões com `if / elif / else` na ordem correta.
- Escolher entre `for` e `while` conforme o problema.
- Controlar laços com `break`, `continue` e a cláusula `else`.
- Reproduzir o comportamento de um `do while` em Python.

---

## 📖 Conceito e Teoria

### Indentação: delimita blocos

Em Python, a indentação **não é estética**: é ela que indica onde um bloco começa e termina (papel que em outras linguagens é das chaves `{}`).

```python
saldo = 100
if saldo > 0:
    print("Positivo")    # dentro do bloco
print("Fim")             # fora do bloco
```

A PEP 8 recomenda **4 espaços** por nível. O interpretador exige apenas **consistência** dentro do bloco.

### Estruturas condicionais

```python
nota = 9.5

if nota >= 9:
    faixa = "excelente"
elif nota >= 5:
    faixa = "regular"
else:
    faixa = "insuficiente"

print(faixa)   # excelente
```

- `elif` pode aparecer zero ou mais vezes; `else` zero ou uma, sempre por último.
- Apenas **um** bloco da cadeia executa, e as condições são testadas **em ordem**.
- Expressão condicional (ternário): `status = "ok" if nota >= 5 else "revisar"`.
- Python 3.10+ tem o `match/case` (*structural pattern matching*) para decisões por padrão.

### Estruturas de repetição: `for` e `while`

Python tem **dois** laços. Não existe `do while`.

| | `for` | `while` |
|---|-------|---------|
| Percorre | um iterável | repete enquanto uma condição for verdadeira |
| Indicado quando | o número de repetições é **conhecido** ou há uma coleção | o número de repetições **não** é conhecido |

```python
for fruta in ["maçã", "uva"]:
    print(fruta)

contador = 0
while contador < 3:
    print(contador)
    contador += 1
```

### `range`

Gera inteiros **sob demanda**: `range(início, fim, passo)`.

```python
print(list(range(3)))          # [0, 1, 2]  (fim é exclusivo)
print(list(range(2, 10, 3)))   # [2, 5, 8]
print(list(range(5, 0, -2)))   # [5, 3, 1]
```

Só aceita `int` (`range(0.5, 3)` gera `TypeError`). Em Python 3 é um tipo de sequência imutável, e não uma lista.

### `break`, `continue` e `pass`

```python
for n in range(10):
    if n == 6:
        break          # encerra o laço
    if n % 2 == 0:
        continue       # pula para a próxima iteração
    print(n)           # 1, 3, 5
```

| Instrução | Efeito |
|-----------|--------|
| `break` | encerra o laço **mais interno** |
| `continue` | pula o resto da iteração atual |
| `pass` | não faz nada; só ocupa o bloco |

### `else` em laços

O `else` roda **se o laço terminar sem `break`**:

```python
for n in [1, 3, 5]:
    if n % 2 == 0:
        print("achou par")
        break
else:
    print("nenhum par")   # executa, pois não houve break
```

### Equivalente do `do while`

O PEP 315 propôs um `do while`, mas foi **rejeitado**. O padrão idiomático é:

```python
while True:
    valor = input("Digite um número positivo: ")
    if valor.isdigit() and int(valor) > 0:
        break
```

O bloco roda **ao menos uma vez**, e a condição de saída fica no final.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Medir o recuo | *Tokenizer* do CPython | Gera tokens `INDENT` e `DEDENT` a cada mudança de nível |
| Delimitar blocos | *Parser* | Usa `INDENT`/`DEDENT` como delimitadores |
| Avaliar `if`/`while` | Interpretador | Calcula a *truthiness* (`__bool__` ou `__len__`) da expressão |
| Percorrer no `for` | Interpretador | Chama `iter()` e depois `__next__()` até receber `StopIteration` |
| Gerar valores do `range` | Objeto `range` | Guarda só `start`, `stop`, `step` e calcula cada valor quando pedido |
| Definir quando o `while` termina | **O programador** | Atualizar a condição ou usar `break`; senão, laço infinito |

Erros de indentação: `IndentationError: expected an indented block`, `unindent does not match any outer indentation level` e `TabError` (mistura ambígua de tabs e espaços).

---

## 💻 Exemplos Práticos

### Exemplo 1: Menu com validação

```python
opcoes = {"1": "depositar", "2": "sacar", "0": "sair"}

while True:
    escolha = input("Opção (1, 2 ou 0): ")
    if escolha in opcoes:
        print(f"Você escolheu: {opcoes[escolha]}")
        break
    print("Opção inválida.")
```

### Exemplo 2: Acumulando totais em análise de dados

```python
vendas = [120.0, 80.5, -10.0, 300.0]   # -10.0 é um dado inválido

total = 0.0
for valor in vendas:
    if valor < 0:
        continue          # ignora dados inválidos
    total += valor

print(f"Total: {total:.2f}")   # Total: 500.50
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Condições na ordem errada em `elif` | O primeiro teste verdadeiro encerra a cadeia | Começar pela condição **mais específica** |
| Loop infinito no `while` | A variável de controle nunca muda | Atualizar a condição; cuidado com `continue` **antes** do incremento |
| `break` não sair de laços aninhados | Só encerra o laço mais interno | Usar flag, função com `return` ou exceção. Não há *labeled break* |
| Achar que `range(3)` inclui o 3 | `fim` é exclusivo | Lembrar: `0, 1, 2` |
| Esperar `do while` | Não existe em Python | Usar `while True` + `break` |
| `for ... else` ser lido como "se não houver itens" | O `else` roda quando **não** houve `break` | Ler como "não encontrou" |
| `[]`, `0`, `""`, `None` serem falsos em `if` | *Truthiness* | Ser explícito quando a diferença importar (`x is None`) |
| Misturar tabs e espaços | O tokenizer não consegue comparar o recuo | Configurar o editor para 4 espaços |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **`for` para número conhecido, `while` para condição.** Não é regra absoluta: é possível percorrer um iterável com `while`, mas é mais verboso e sujeito a erro.
- **`while True` + `break`** é padrão legítimo para menus e validação, mesmo parecendo um laço infinito.
- **`enumerate` em vez de `range(len(...))`** quando precisar do índice: `for i, x in enumerate(lista)`.
- **Evitar `else` em laços** se o time não o conhece bem: é válido, mas pouco familiar.
- **Walrus (`:=`, 3.8+):** `while (linha := input()) != "sair":` é opção de estilo, não substituto direto do `do while`.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] A ordem das condições em `if/elif` está correta (específica antes de genérica)?
- [ ] Todo `while` tem uma saída garantida?
- [ ] O recuo foi preservado ao colar o código no editor?
- [ ] O laço usa `range(len(lista))` onde `enumerate` seria mais claro?
- [ ] Há `break`/`continue` dentro de laços aninhados com a intenção de sair de todos?

---

## 📝 Perguntas de Fixação

**1.** Qual a função principal da indentação em um programa Python?

a) É opcional, mas recomendada pela legibilidade.
b) Nenhuma das alternativas.
c) Manter o código legível e manutenível.
d) Permitir ao interpretador determinar onde um bloco inicia e termina.
e) Tornar a execução mais rápida.

<details>
<summary>Ver resposta</summary>

**Resposta: d)**

**Por quê:** o *tokenizer* gera `INDENT`/`DEDENT` e o *parser* os usa como delimitadores. A legibilidade (c) é efeito colateral, e não a função principal.

</details>

**2.** "O `while` é usado para percorrer um iterável. Faz sentido usá-lo quando sabemos o número exato de repetições." Verdadeiro ou falso?

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.**

**Por quê:** quem percorre iteráveis é o `for`; com número conhecido de repetições, o indicado é o `for`. O `while` serve quando **não** sabemos quantas voltas serão necessárias.

</details>

**3.** Quais são as estruturas de repetição disponíveis em Python?

a) `for` e `else`  b) `do while` e `for`  c) Nenhuma das alternativas  d) `for` e `while`  e) `for` e `if`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `for` e `while`

**Por quê:** `do while` não existe; `if` é condicional; `else` é complemento do laço.

</details>

**4.** Qual comando interrompe o ciclo de iteração de `for` e `while`?

a) `end`  b) Nenhuma das alternativas  c) `continue`  d) `break`  e) `stop`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `break`

**Por quê:** `continue` apenas pula a iteração atual.

</details>

**5.** Qual comando pula um ciclo de iteração?

a) `ignore`  b) `skip`  c) Nenhuma das alternativas  d) `continue`  e) `gonext`

<details>
<summary>Ver resposta</summary>

**Resposta: d)** `continue`

</details>

**6.** `range` é uma função built-in que produz uma sequência de números inteiros. Verdadeiro ou falso?

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro** (resposta esperada em cursos).

**Rigor técnico:** em Python 3, `range` é, de fato, uma **classe** (`type(range(3))` é `<class 'range'>`) que produz uma sequência imutável sob demanda. No Python 2 era uma função que devolvia lista.

</details>

**7.** Quais são as estruturas condicionais disponíveis em Python?

a) `if / elif / else`  b) Nenhuma das alternativas  c) `if / while / else`  d) `if / for`  e) `if / for / else`

<details>
<summary>Ver resposta</summary>

**Resposta: a)** `if / elif / else`

**Por quê:** `while` e `for` são repetição. **Ressalva:** em 3.10+ existe também `match/case`.

</details>

---

## 🧠 Resumo Rápido

- A indentação é **sintaxe**: delimita blocos.
- `if/elif/else`: só um bloco executa; a **ordem** importa.
- `for` para iteráveis/número conhecido; `while` para condição.
- `range(fim)`: `fim` é exclusivo; é lazy, e não lista.
- `break` encerra, `continue` pula, `pass` não faz nada.
- Não existe `do while`: use `while True` + `break`.
- O `else` do laço roda quando **não** houve `break`.

---

## 🔗 Referências e Próximos Passos

- Controle de fluxo: https://docs.python.org/3/tutorial/controlflow.html
- PEP 315 (rejeitada): https://peps.python.org/pep-0315/
- Próxima aula: `01-06-manipulacao-de-strings.md`
