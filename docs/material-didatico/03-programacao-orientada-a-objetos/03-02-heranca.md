# 3.2 - Herança

> **Módulo:** 3 - Programação Orientada a Objetos | **Nível:** Intermediário | **Tempo estimado:** 1h30
> **Pré-requisitos:** `03-01-introducao-a-poo.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-18

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Criar uma classe filha que herda de uma classe pai.
- Sobrescrever métodos e reaproveitar o comportamento do pai com `super()`.
- Explicar o **MRO** e o funcionamento da herança múltipla.
- Prever a saída de código que combina `super()` e `self.__class__`.
- Decidir entre herança e composição.

---

## 📖 Conceito e Teoria

**Herança** é a capacidade de uma **classe filha** (subclasse, derivada) herdar as características (atributos) e os comportamentos (métodos) de uma **classe pai** (superclasse, base). A filha pode **acrescentar** novos membros ou **sobrescrever** os herdados.

### Sintaxe Básica

```python
class Conta:                                 # classe pai
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

class ContaPoupanca(Conta):                  # classe filha
    def __init__(self, titular, saldo=0, taxa=0.005):
        super().__init__(titular, saldo)     # reaproveita a inicialização do pai
        self.taxa = taxa

    def render(self):                        # comportamento novo
        self.saldo += self.saldo * self.taxa

p = ContaPoupanca("Ana", 1000)
p.depositar(200)                             # herdado
p.render()
print(p.saldo)                               # 1206.0
print(isinstance(p, Conta))                  # True
print(issubclass(ContaPoupanca, Conta))      # True
```

Toda classe herda, direta ou indiretamente, de `object`.

### `super()`: invocar comportamentos da classe pai

```python
class Conta:
    def descricao(self):
        return "Conta genérica"

class ContaPoupanca(Conta):
    def descricao(self):
        base = super().descricao()           # método do pai
        return f"{base} (poupança)"

print(ContaPoupanca().descricao())           # Conta genérica (poupança)
```

`super()` **não** é palavra reservada: é uma função embutida (na prática, uma classe). Seu nome tecnicamente pode ser sobrescrito, mas não deve.

### Herança múltipla: o Python implementa

```python
class A:
    def saudar(self): return "A"

class B(A):
    def saudar(self): return "B"

class C(A):
    def saudar(self): return "C"

class D(B, C):                               # herança múltipla
    pass

print(D().saudar())                          # B
print([c.__name__ for c in D.__mro__])       # ['D', 'B', 'C', 'A', 'object']
```

O **MRO** (*Method Resolution Order*) define a ordem de busca: a própria classe, depois os pais da esquerda para a direita, respeitando a hierarquia, e por fim `object`. O algoritmo se chama **C3 linearization**.

### O que `bar.hello()` imprime e retorna?

```python
class Foo:
    def hello(self):
        print(self.__class__.__name__.lower())

class Bar(Foo):
    def hello(self):
        return super().hello()

bar = Bar()
bar.hello()            # imprime: bar
print(bar.hello())     # imprime: bar, e depois None
```

- `bar.hello()` executa o método de `Bar`, que chama o de `Foo` por `super()` **com o mesmo `self`**.
- `self.__class__` aponta para a classe **real** do objeto (`Bar`), e não para onde o método foi escrito.
- O texto vem do `print` de `Foo`. O **valor retornado** é `None`, pois `Foo.hello` não tem `return`.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Calcular o MRO | Interpretador (C3) | Gera uma ordem única de busca ao criar a classe; se for impossível, `TypeError` na definição |
| `obj.metodo()` | Interpretador | Procura `metodo` na ordem do MRO e executa a primeira ocorrência |
| `super()` | Interpretador | Devolve um *proxy* que continua a busca **na classe seguinte do MRO**, com o mesmo `self` |
| Chamar o `__init__` do pai | **O programador** | Se a filha define `__init__` e não chama `super().__init__()`, o pai **não** inicializa |
| Verificar parentesco | `isinstance` / `issubclass` | Consultam o MRO |

---

## 💻 Exemplos Práticos

### Exemplo 1: Sobrescrever e reaproveitar

```python
class Relatorio:
    def gerar(self):
        return ["cabeçalho"]

class RelatorioVendas(Relatorio):
    def gerar(self):
        linhas = super().gerar()
        linhas.append("total de vendas")
        return linhas

print(RelatorioVendas().gerar())   # ['cabeçalho', 'total de vendas']
```

### Exemplo 2: Mixin (herança múltipla com propósito único)

```python
import json

class JsonMixin:
    def para_json(self):
        return json.dumps(self.__dict__)

class Produto(JsonMixin):
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

print(Produto("caneta", 2.5).para_json())   # {"nome": "caneta", "preco": 2.5}
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Achar que o Python **não** tem herança múltipla | Tem, via `class C(A, B)` | Consultar `C.__mro__` |
| Esquecer `super().__init__()` na filha | O `__init__` da filha substitui o do pai | Chamar `super().__init__(...)` |
| Ler `super()` como "o pai direto" | É o **próximo no MRO** | Conferir o MRO em herança múltipla |
| Confundir o que **imprime** com o que **retorna** | Método sem `return` devolve `None` | Ler o `print` e o `return` separadamente |
| Esperar `foo` quando `self.__class__` é `Bar` | `self.__class__` é a classe **real** | Lembrar que é avaliado em tempo de execução |
| Chamar `Conta.metodo(self)` direto | Fixa a classe e quebra a cooperação em múltiplas hierarquias | Usar `super()` |
| Usar `call`, `parent` ou `__super__` | Não existem | `super()` |
| Herdar por "reuso" quando não há relação "é um" | Acoplamento forte | Considerar composição |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Herança para "é um"; composição para "tem um".** *Contexto:* hierarquias rasas e bem definidas funcionam bem; a regra é uma orientação, e não uma lei.
- **Herança múltipla com mixins** pequenos e sem estado próprio. Evitar hierarquias que exijam consultar o MRO a cada leitura.
- **Sempre chamar `super().__init__(...)`** quando o pai tiver inicialização.
- **Preferir `isinstance`** a comparar `type(x) == Classe`, pois respeita subclasses.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Toda filha com `__init__` chama `super().__init__()`?
- [ ] A herança modela uma relação "é um"?
- [ ] Os métodos sobrescritos retornam o mesmo tipo de valor que o pai?
- [ ] Há herança múltipla sem necessidade? O MRO foi conferido?
- [ ] Um método que deveria **retornar** um valor só o está imprimindo?

---

## 📝 Perguntas de Fixação

**1.** Em programação, herança é a capacidade de uma classe filha derivar ou herdar as características e comportamentos da classe pai (base). (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

</details>

**2.** Python não implementa herança múltipla. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.** Python implementa, e resolve a ordem de busca pelo MRO (C3).

</details>

**3.** Qual o retorno do código abaixo?

```python
class Foo:
    def hello(self):
        print(self.__class__.__name__.lower())

class Bar(Foo):
    def hello(self):
        return super().hello()

bar = Bar()
bar.hello()
```

a) `foo bar`  b) `bar`  c) `foo.py`  d) `None`  e) O código irá retornar erro

<details>
<summary>Ver resposta</summary>

**Resposta: b)** `bar`

**Por quê:** `self.__class__` é `Bar`. **Rigor técnico:** o que **aparece** é `bar`; o valor **retornado** é `None`, que o REPL não exibe. A resposta esperada é a saída exibida.

</details>

**4.** Qual a palavra reservada que utilizamos para invocar comportamentos (métodos) da classe pai?

a) `call`  b) `__call__`  c) `__super__`  d) `parent`  e) `super`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `super`

**Rigor técnico:** `super` é uma função embutida, e não uma palavra reservada. `__call__` torna uma instância chamável.

</details>

---

## 🧠 Resumo Rápido

- A filha herda atributos e métodos da pai; pode acrescentar e sobrescrever.
- `super()` invoca o **próximo no MRO**, com o mesmo `self`.
- Python **tem** herança múltipla; o MRO define a ordem de busca.
- Filha com `__init__` próprio precisa chamar `super().__init__()`.
- Imprimir é diferente de retornar: método sem `return` devolve `None`.

---

## 🔗 Referências e Próximos Passos

- Herança: https://docs.python.org/3/tutorial/classes.html#inheritance
- `super()`: https://docs.python.org/3/library/functions.html#super
- MRO (C3): https://docs.python.org/3/howto/mro.html
- Próxima aula: `03-03-encapsulamento.md`