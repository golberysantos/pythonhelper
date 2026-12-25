# 3.4 - Polimorfismo

> **Módulo:** 3 - Programação Orientada a Objetos | **Nível:** Intermediário | **Tempo estimado:** 1h
> **Pré-requisitos:** `03-03-encapsulamento.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-18

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Definir polimorfismo e identificá-lo em código.
- Distinguir polimorfismo **por herança** e por ***duck typing***.
- Explicar por que `len()` é uma função polimórfica.
- Reconhecer que o Python não tem sobrecarga de métodos por assinatura.

---

## 📖 Conceito e Teoria

**Polimorfismo** é a capacidade de um mesmo código (função ou método) funcionar com objetos de **tipos diferentes**, cada um respondendo **à sua maneira** à mesma chamada.

### Polimorfismo por herança (sobrescrita)

Uma função recebe um objeto de uma classe **mais abstrata**; cada subclasse fornece o seu comportamento.

```python
class Animal:                          # classe mais abstrata
    def falar(self):
        raise NotImplementedError

class Cachorro(Animal):
    def falar(self):
        return "Au"

class Gato(Animal):
    def falar(self):
        return "Miau"

def emitir_som(animal):                # função polimórfica
    print(animal.falar())

emitir_som(Cachorro())   # Au
emitir_som(Gato())       # Miau
```

A função não precisa saber qual subclasse recebeu: o método executado é o da classe **real** do objeto.

### Polimorfismo por *duck typing* (sem herança)

"Se anda como um pato e grasna como um pato, é um pato." Basta o objeto **ter o método**:

```python
class Robo:                            # sem relação com Animal
    def falar(self):
        return "Bip"

def emitir_som(obj):                   # a mesma função, sem checar o tipo
    print(obj.falar())

emitir_som(Robo())                     # Bip
```

### `len()`: uma função polimórfica da biblioteca padrão

```python
print(len("Python"))              # 6
print(len([1, 2, 3]))             # 3
print(len({"a": 1, "b": 2}))      # 2
print(len(range(10)))             # 10

class Carrinho:
    def __init__(self, itens):
        self.itens = itens

    def __len__(self):            # torna a classe compatível com len()
        return len(self.itens)

print(len(Carrinho(["a", "b"])))  # 2
```

`str`, `list` e `dict` não compartilham uma classe base com `__len__`: o que os une é o **protocolo** (o método especial).

### Python não tem sobrecarga por assinatura

Em linguagens com sobrecarga, dois métodos com o mesmo nome e parâmetros diferentes convivem. Em Python, o segundo **substitui** o primeiro:

```python
class Calculadora:
    def somar(self, a, b):
        return a + b

    def somar(self, a, b, c):      # substitui a versão anterior
        return a + b + c

calc = Calculadora()
try:
    calc.somar(1, 2)
except TypeError:
    print("TypeError: a primeira versão foi substituída")
```

Alternativas: parâmetros com valor padrão, `*args`, ou `functools.singledispatch` (despacho pelo tipo do primeiro argumento):

```python
from functools import singledispatch

@singledispatch
def descrever(x):
    return "qualquer coisa"

@descrever.register
def _(x: int):
    return "inteiro"

@descrever.register
def _(x: str):
    return "texto"

print(descrever(1), descrever("a"), descrever(2.5))   # inteiro texto qualquer coisa
```

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| `objeto.metodo()` | Interpretador (ligação dinâmica) | Procura o método na classe **real** do objeto, seguindo o MRO |
| Escolher o comportamento | A **subclasse** (sobrescrita) ou o **objeto** (*duck typing*) | Cada um fornece sua versão do método |
| Verificar parentesco entre classes | **Ninguém**, no *duck typing* | Só importa se o método existe; se não existir, `AttributeError` |
| `len(obj)` | Interpretador | Chama `type(obj).__len__(obj)`; o resultado deve ser `int` não negativo |
| Garantir um contrato | `abc.ABC` + `@abstractmethod`, ou `typing.Protocol` + `mypy` | Exigem a interface de forma explícita ou estática |

---

## 💻 Exemplos Práticos

### Exemplo 1: Tarifa por tipo de conta

```python
class Conta:
    def calcular_tarifa(self):
        return 0.0

class ContaCorrente(Conta):
    def calcular_tarifa(self):
        return 15.0

class ContaPoupanca(Conta):
    def calcular_tarifa(self):
        return 0.0

def total_tarifas(contas):
    return sum(c.calcular_tarifa() for c in contas)

print(total_tarifas([ContaCorrente(), ContaPoupanca(), ContaCorrente()]))   # 30.0
```

### Exemplo 2: Fontes de dados diferentes, mesma interface

```python
class FonteCsv:
    def ler(self):
        return [1, 2, 3]

class FonteApi:
    def ler(self):
        return [10, 20]

def processar(fonte):
    return sum(fonte.ler())

print(processar(FonteCsv()), processar(FonteApi()))   # 6 30
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Definir encapsulamento como "mesmo nome, tipos diferentes" | É a definição de polimorfismo | Separar os conceitos |
| Achar que polimorfismo exige herança | Em Python, *duck typing* dispensa | Distinguir polimorfismo de subtipo e *duck typing* |
| Esperar sobrecarga por assinatura | O segundo `def` substitui o primeiro | `*args`, padrões ou `singledispatch` |
| Interface incompleta só falhar na chamada | Sem verificação prévia | `abc.ABC`, `Protocol` e `mypy` |
| `len(5)`, `len(None)` | `TypeError`: sem `__len__` | Conferir o tipo |
| `len()` em gerador | Geradores não têm `__len__` | Converter com `list()` (consome o gerador) |
| Esquecer `NotImplementedError` na base | O erro aparece depois, de forma confusa | Levantar na classe abstrata |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Programar para a interface, e não para a classe concreta**: aceite qualquer objeto com o método necessário.
- ***Duck typing* para flexibilidade; ABC/`Protocol` quando o contrato importa.** *Contexto:* em scripts pequenos, o *duck typing* puro basta; em bibliotecas e times grandes, contratos explícitos evitam erros tardios.
- **Implementar métodos especiais** (`__len__`, `__iter__`, `__str__`) para integrar suas classes ao restante da linguagem.
- **Preferir `isinstance` com cautela:** muitas verificações de tipo anulam o benefício do polimorfismo.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] A função recebe `list` especificamente, quando poderia aceitar qualquer iterável?
- [ ] Há cadeias de `if isinstance(...)` onde um método polimórfico resolveria?
- [ ] A classe base lança `NotImplementedError` ou usa `@abstractmethod`?
- [ ] Alguém espera sobrecarga por assinatura (dois métodos com o mesmo nome)?

---

## 📝 Perguntas de Fixação

**1.** Em Python é possível criar uma função polimórfica, basta a mesma receber um argumento que é especializado de uma classe mais abstrata. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Rigor técnico:** é **suficiente**, mas não **necessário**: o *duck typing* também produz polimorfismo.

</details>

**2.** Um método polimórfico pode se comportar de diferentes formas, uma vez que referencia tipo de classes mais abstratas. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Por quê:** a ligação dinâmica escolhe a versão da classe real. Em Python, a "referência abstrata" é uma expectativa de interface, e não uma declaração verificada.

</details>

**3.** A função `len` da biblioteca padrão é uma função polimórfica. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.** Funciona com tipos distintos porque cada um implementa `__len__`.

</details>

**4.** É possível ter polimorfismo sem herança. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta (gabarito do curso): Falso.**

**Rigor técnico (divergência registrada):** em Python, o polimorfismo sem herança **existe**, por *duck typing*: as classes `Cachorro` e `Robo` não têm ancestral em comum, e `len()` funciona com `str`, `list` e `dict` sem uma base comum. O gabarito parece adotar o **polimorfismo de subtipo** (subclasses sobrescrevendo métodos de uma classe mais abstrata), modelo comum em linguagens de tipagem estática. Em prova, vale o gabarito do curso; para entender a linguagem, vale a definição ampla.

</details>

---

## 🧠 Resumo Rápido

- Polimorfismo: o mesmo código funciona com tipos diferentes, e cada um responde à sua maneira.
- Duas formas em Python: **sobrescrita** (herança) e ***duck typing***.
- `len()` é polimórfica via `__len__`.
- Python não tem sobrecarga por assinatura.
- Encapsulamento ≠ polimorfismo.
- Contrato explícito: `abc.ABC` ou `typing.Protocol` (próxima aula do módulo).

---

## 🔗 Referências e Próximos Passos

- Modelo de dados (`__len__`): https://docs.python.org/3/reference/datamodel.html#object.__len__
- `functools.singledispatch`: https://docs.python.org/3/library/functools.html#functools.singledispatch
- `typing.Protocol`: https://docs.python.org/3/library/typing.html#typing.Protocol
- Próxima aula: `03-05-interfaces-e-classes-abstratas.md`