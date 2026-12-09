# 1.4 - Operadores

> **Módulo:** 1 - Fundamentos | **Nível:** Básico | **Tempo estimado:** 1h
> **Pré-requisitos:** `01-03-convencoes-de-nomenclatura-pep8.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Classificar os operadores de Python em aritméticos, de atribuição, de comparação, lógicos, de associação e de identidade.
- Prever o resultado de expressões usando as regras de **precedência** e **associatividade**.
- Escolher corretamente entre `==`, `is` e `in`.
- Evitar armadilhas de `//`, `%`, `and`/`or` e `+=`.

---

## 📖 Conceito e Teoria

Operadores são símbolos ou palavras reservadas que combinam valores (operandos) e produzem um resultado. Em Python, todo operador é, por baixo, uma chamada a um **método especial** do objeto (`+` chama `__add__`, `>=` chama `__ge__`, `in` chama `__contains__`).

| Categoria | Operadores | Devolve |
|-----------|-----------|---------|
| Aritméticos | `+  -  *  /  //  %  **` | número |
| Atribuição | `=  +=  -=  *=  /=  //=  %=  **=` | (altera o nome) |
| Comparação | `==  !=  <  <=  >  >=` | `bool` |
| Lógicos | `and  or  not` | operando ou `bool` |
| Associação | `in  not in` | `bool` |
| Identidade | `is  is not` | `bool` |

### Sintaxe Básica

```python
saldo = 500
saque = 200

print(saldo >= saque)          # True  (comparação)
print("an" in "banana")        # True  (associação)
print(saldo is None)           # False (identidade)
print(not saldo >= saque)      # False (lógico)
```

### Aritméticos: o cuidado com `/`, `//` e `%`

```python
print(5 / 2)     # 2.5  -> divisão "verdadeira": sempre float
print(5 // 2)    # 2    -> divisão inteira (arredonda para BAIXO)
print(-5 // 2)   # -3   -> piso, e não "truncar"
print(5 % 2)     # 1    -> resto
print(2 ** 10)   # 1024 -> potência
```

`//` e `%` são coerentes: `a == (a // b) * b + a % b`.

### Atribuição aumentada

```python
saldo = 500
saldo += 300     # saldo = saldo + 300
print(saldo)     # 800
```

### Comparação

```python
saldo, saque = 500, 500
print(saldo >= saque)      # True  (maior OU igual)
print(0 < saque <= saldo)  # True  (comparação encadeada)
```

Não existe `> or ==`: `>=` já faz as duas coisas.

### Lógicos

`not` nega (e `!` **não** existe em Python). `and` e `or` fazem **curto-circuito** e devolvem um dos operandos, não necessariamente `bool`:

```python
print("" or "padrão")   # padrão
print(0 and 10)         # 0
print(not [])           # True
```

### Associação (`in`, `not in`)

Verifica se um objeto está presente em uma coleção:

```python
print("an" in "banana")            # True  (substring em str)
print(3 in [1, 2, 3])              # True
print("a" in {"a": 1, "b": 2})     # True  (em dict, testa as CHAVES)
print(1 not in (2, 3))             # True
```

### Identidade (`is`, `is not`)

Verifica se duas referências apontam para **o mesmo objeto**:

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b)   # True  (mesmo conteúdo)
print(a is b)   # False (objetos distintos)
print(a is c)   # True  (mesmo objeto)
```

| Pergunta | Operador |
|----------|----------|
| O **conteúdo** é igual? | `==` |
| É **exatamente o mesmo objeto**? | `is` |
| O item **está dentro** da coleção? | `in` |

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Aplicar precedência e associatividade | *Parser* do CPython | Monta a árvore sintática (AST) respeitando a gramática |
| Avaliar a árvore | Interpretador | Executa os nós, dos mais internos para os mais externos |
| `a >= b` | Objeto `a` | Chama `a.__ge__(b)`; se devolver `NotImplemented`, tenta `b.__le__(a)`; se nenhum souber, `TypeError` |
| `x in c` | Contêiner `c` | Chama `c.__contains__(x)`; senão itera com `__iter__` comparando com `==` |
| `a is b` | Interpretador | Compara a identidade (`id(a) == id(b)`); **não** chama `__eq__` |
| `not x` | Interpretador | Avalia a *truthiness* (`__bool__` ou `__len__`) e devolve `bool` |
| `x += y` | Objeto `x` | Tenta `__iadd__`; se não existir, usa `__add__` e **reatribui** o nome |

### Precedência (do maior para o menor nível)

1. Parênteses `( )`
2. `**` (associa da **direita** para a esquerda)
3. Unários: `+x`, `-x`
4. `*`, `/`, `//`, `%`
5. `+`, `-`
6. Comparações, `in`, `not in`, `is`, `is not`
7. `not`
8. `and`
9. `or`

Operadores do **mesmo nível** são avaliados da esquerda para a direita (exceto `**`).

```python
print(2 + 3 * 4)        # 14, e não 20
print(10 / 2 * 5)       # 25.0 (esquerda para a direita)
print(2 ** 3 ** 2)      # 512  = 2 ** (3 ** 2)
print(-2 ** 2)          # -4   = -(2 ** 2)
print((22 - 10) * 3)    # 36
print(22 - 10 * 3)      # -8   (sem parênteses)
```

> A leitura da expressão **não** depende da ordem em que os operadores foram escritos. A esquerda para a direita só atua como critério de **desempate** entre operadores do mesmo nível.

---

## 💻 Exemplos Práticos

### Exemplo 1: Validar um saque

```python
LIMITE_SAQUE = 1000

saldo = 500
saque = 300

if 0 < saque <= saldo and saque <= LIMITE_SAQUE:
    saldo -= saque
    print(f"Saque realizado. Saldo: {saldo}")   # Saque realizado. Saldo: 200
else:
    print("Saque negado.")
```

### Exemplo 2: Filtro em análise de dados

```python
idades = [17, 25, 40, 70, 15]
categorias_validas = {"A", "B"}
categoria = "A"

elegiveis = [i for i in idades if 18 <= i <= 65]
print(elegiveis)                       # [25, 40]
print(categoria in categorias_validas) # True
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Usar `is` para comparar valores | `is` compara identidade, não conteúdo | Usar `==`; reservar `is` para `None`, `True`, `False` |
| `a = 256; b = 256; a is b` dá `True`, mas com `1000` pode dar `False` | O CPython reaproveita inteiros pequenos (*interning*): é **detalhe de implementação**, não garantia | Nunca depender disso |
| `-5 // 2` resultar em `-3` | `//` é piso, não truncamento | Usar `int(-5 / 2)` se quiser truncar (dá `-2`) |
| `-2 ** 2` dar `-4` | `**` tem precedência maior que o `-` unário | Usar parênteses: `(-2) ** 2` |
| `not a == b` ser lido como `(not a) == b` | `not` tem precedência **menor** que comparações | Na verdade é `not (a == b)`; use parênteses para deixar claro |
| `and`/`or` devolverem não-`bool` | Devolvem um dos operandos | Usar `bool(...)` se precisar de `True`/`False` |
| Em `dict`, `in` testar valores | `in` testa as **chaves** | Usar `in d.values()` para valores |
| `+=` em listas alterar outras referências | `__iadd__` modifica **no lugar** | Copiar a lista quando necessário (`b = a.copy()`) |
| `0.1 + 0.2 == 0.3` ser `False` | Imprecisão de ponto flutuante | Usar `math.isclose` ou `decimal.Decimal` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Parênteses na dúvida:** deixam a intenção explícita, mesmo quando a precedência já resolveria. *Contexto:* em expressões triviais (`a + b * c`), o excesso atrapalha a leitura.
- **`x is None`** em vez de `x == None`: é o uso idiomático da identidade.
- **`x not in lista`** em vez de `not x in lista`: ambos funcionam, mas o primeiro é o estilo recomendado.
- **`in` com `set`** quando há muitas consultas: custo médio O(1), contra O(n) em listas. *Contexto:* para poucos itens, a diferença é irrelevante.
- **Comparação encadeada** (`0 < x <= 10`) é mais legível que `0 < x and x <= 10`.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Há `is` comparando números ou textos? Deveria ser `==`.
- [ ] Filtros com `and`/`or` e `not` estão com parênteses onde há risco de leitura ambígua?
- [ ] Divisões usam `/` ou `//` de acordo com a intenção (float ou inteiro)?
- [ ] Valores monetários estão em `float`? Considere `Decimal`.
- [ ] Um `in` em lista grande dentro de laço? Pode ser trocado por `set`.

---

## 📝 Perguntas de Fixação

**1.** O que são os operadores de associação?

a) Comparam se dois objetos ocupam a mesma posição na memória.
b) Nenhuma das alternativas.
c) Definem o valor inicial ou sobrescrevem o valor de uma variável.
d) Executam operações matemáticas, como adição e subtração.
e) Verificam se um objeto está presente em uma sequência.

<details>
<summary>Ver resposta</summary>

**Resposta: e)**

**Por quê:** são `in` e `not in`, e o contêiner à direita responde via `__contains__`.
**Por que as outras caem:** a) descreve os operadores de **identidade**; c) os de **atribuição**; d) os **aritméticos**.

</details>

**2.** Quais são os operadores de identidade?

a) `is` e `is not`
b) Nenhuma das alternativas.
c) `not` e `and`
d) `and`, `or` e `not`
e) `is`, `and` e `or`

<details>
<summary>Ver resposta</summary>

**Resposta: a)** `is` e `is not`

**Por quê:** comparam a identidade do objeto. **Por que as outras caem:** `and`, `or` e `not` são operadores **lógicos**.

</details>

**3.** Como o interpretador define a precedência dos operadores?

a) Da direita para a esquerda, na ordem em que foram definidos.
b) Parênteses, expoentes, multiplicações e divisões (esquerda para a direita), somas e subtrações (esquerda para a direita).
c) Somas e subtrações, multiplicações e divisões, parênteses e expoentes.
d) Da esquerda para a direita, na ordem em que foram definidos.
e) Nenhuma das alternativas.

<details>
<summary>Ver resposta</summary>

**Resposta: b)**

**Por quê:** a gramática fixa os níveis. **Ressalva:** é uma simplificação (não lista todos os níveis), e `**` associa à direita.

</details>

**4.** Qual operador verifica se `saldo` é maior ou igual a `saque`?

a) Nenhuma das alternativas.
b) `saldo > saque`
c) `saldo > or == saque`
d) `saldo <= saque`
e) `saldo >= saque`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `saldo >= saque`

**Por quê:** `>` exclui a igualdade; `> or ==` é `SyntaxError`; `<=` inverte o sentido.

</details>

**5.** Qual é o operador de negação para uma expressão lógica?

a) `not`
b) `and`
c) Nenhuma das alternativas.
d) `or`
e) `!`

<details>
<summary>Ver resposta</summary>

**Resposta: a)** `not`

**Por quê:** `!` sozinho gera `SyntaxError` em Python.

</details>

**6.** `x = (22 - 10) * 3`. Qual o valor de `x`?

a) 12 b) 36 c) 8 d) -8 e) 1

<details>
<summary>Ver resposta</summary>

**Resposta: b)** 36

**Por quê:** os parênteses são avaliados primeiro (`12`), depois `12 * 3`. Sem parênteses, daria `-8`.

</details>

**7.** `saldo = 500` e `saldo += 300`. Qual o valor de `saldo`?

a) 300 b) Nenhuma das alternativas c) 200 d) 500 e) 800

<details>
<summary>Ver resposta</summary>

**Resposta: e)** 800

**Por quê:** `int` é imutável: `__add__` cria um novo objeto e o nome é **reatribuído**.

</details>

---

## 🧠 Resumo Rápido

- `==` compara conteúdo, `is` compara identidade, `in` testa pertencimento.
- Precedência: parênteses, `**`, unários, `* / // %`, `+ -`, comparações, `not`, `and`, `or`.
- `//` é piso (`-5 // 2 = -3`); `/` sempre devolve `float`.
- `and`/`or` fazem curto-circuito e devolvem operandos.
- `!` não existe; use `not`.
- Em dúvida de precedência, use parênteses.

---

## 🔗 Referências e Próximos Passos

- Expressões: https://docs.python.org/3/reference/expressions.html
- Operadores de comparação e associação: https://docs.python.org/3/reference/expressions.html#comparisons
- Próxima aula: `01-05-estruturas-condicionais-e-repeticao.md`
