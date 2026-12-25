# 3.1 - Introdução à Programação Orientada a Objetos

> **Módulo:** 3 - Programação Orientada a Objetos | **Nível:** Intermediário | **Tempo estimado:** 1h30
> **Pré-requisitos:** `02-05-funcoes.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-21

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Explicar a diferença entre **classe** e **objeto (instância)**.
- Criar classes com atributos e métodos.
- Distinguir `__new__`, `__init__` e `__del__` no ciclo de vida de um objeto.
- Diferenciar atributos de instância e de classe.
- Explicar por que a POO é um **paradigma**, e não um recurso especial do Python.

---

## 📖 Conceito e Teoria

A **Programação Orientada a Objetos (POO)** organiza o código em **objetos**, que combinam **dados** (características) e **comportamentos**.

| Conceito | Papel | Em Python |
|----------|-------|-----------|
| **Classe** | Molde que define características e comportamentos | `class ContaCorrente:` |
| **Objeto / instância** | Realização concreta da classe, com estado próprio | `ContaCorrente("Ana")` |
| **Atributo** | Característica (dado) | `self.saldo` |
| **Método** | Comportamento (função ligada ao objeto) | `def depositar(self, valor)` |

### Sintaxe Básica

```python
class ContaCorrente:                        # classe: o molde
    def __init__(self, titular, saldo=0):
        self.titular = titular              # atributo de instância
        self.saldo = saldo

    def depositar(self, valor):             # método
        self.saldo += valor

conta_ana = ContaCorrente("Ana", 500)       # objeto (instância)
conta_bia = ContaCorrente("Bia")            # outra instância, estado próprio

conta_ana.depositar(100)
print(conta_ana.saldo, conta_bia.saldo)             # 600 0
print(isinstance(conta_ana, ContaCorrente))         # True
print(type(ContaCorrente))                          # <class 'type'>
```

O `self` é a instância sobre a qual o método foi chamado. O Python o passa automaticamente: `conta_ana.depositar(100)` equivale a `ContaCorrente.depositar(conta_ana, 100)`.

### POO é um paradigma, não um recurso especial do Python

A POO é uma **forma de organizar programas** presente em várias linguagens. O Python a **suporta**, mas é **multiparadigma**: também aceita estilo procedural e funcional. Não é obrigatório usar classes.

Além disso, **tudo em Python é objeto**:

```python
def dobro(x):
    return x * 2

print(type(dobro))           # <class 'function'>
print((4).bit_length())      # 3 (até um int tem métodos)
print(type(10))              # <class 'int'>
```

### Ciclo de vida do objeto

| Método | Quando roda | Papel |
|--------|-------------|-------|
| `__new__` | Na criação | **Cria** o objeto (aloca a instância) |
| `__init__` | Logo após a criação | **Inicializa** o objeto (define atributos) |
| `__del__` | Quando o objeto vai ser destruído | **Finalizador** |

```python
class Recurso:
    def __init__(self, nome):
        self.nome = nome
        print(f"{nome} criado")

    def __del__(self):
        print(f"{self.nome} destruído")

a = Recurso("A")      # A criado
b = a                 # segunda referência ao mesmo objeto
del a                 # remove o NOME; o objeto continua vivo (b)
print("depois do del a")
del b                 # última referência: A destruído
```

### Atributos de instância × atributos de classe

```python
class Carrinho:
    itens_padrao = []          # atributo de CLASSE: compartilhado

    def __init__(self):
        self.itens = []        # atributo de INSTÂNCIA: um por objeto

a = Carrinho()
b = Carrinho()
a.itens.append("x")
a.itens_padrao.append("y")
print(b.itens)           # []
print(b.itens_padrao)    # ['y']  (compartilhado!)
```

### Atributo de classe: compartilhado, mas **pode** ser alterado

"Compartilhado" não significa "imutável". Ao ler `obj.atributo`, o Python procura primeiro na **instância** e depois na **classe**:

```python
class Conta:
    banco = "XYZ"                      # atributo de CLASSE
    taxa = 0.01

    def __init__(self, titular):
        self.titular = titular         # atributo de INSTÂNCIA

a = Conta("Ana")
b = Conta("Bia")
print(a.__dict__, b.__dict__)          # {'titular': 'Ana'} {'titular': 'Bia'}

Conta.taxa = 0.02                      # altera na CLASSE
print(a.taxa, b.taxa)                  # 0.02 0.02  (todos enxergam)

a.taxa = 0.05                          # atribuir pela INSTÂNCIA cria outro atributo
print(a.taxa, b.taxa, Conta.taxa)      # 0.05 0.02 0.02

del a.taxa                             # remove o da instância
print(a.taxa)                          # 0.02  (volta a enxergar o da classe)
```

- Atributos de **instância** ficam em `obj.__dict__`: cada objeto tem os seus.
- Atributos de **classe** ficam em `Classe.__dict__` e são compartilhados.
- Atribuir pela instância (`a.taxa = ...`) **não altera** o da classe: cria um novo, que o "esconde". Para alterar o compartilhado, atribua pela **classe** (`Conta.taxa = ...`) ou por um `@classmethod` (`cls.taxa = ...`).
- "Cada objeto tem uma **cópia**" é uma simplificação: o Python não copia o valor. Se dois objetos receberem o **mesmo objeto mutável**, eles o compartilham:

```python
class Cesta:
    def __init__(self, itens):
        self.itens = itens             # guarda a referência recebida

lista = ["a"]
c1 = Cesta(lista)
c2 = Cesta(lista)
c1.itens.append("b")
print(c2.itens)                        # ['a', 'b']  (a mesma lista)
```

Quando isso for um problema, copie na entrada (`self.itens = list(itens)`).

### Tipos de método

| Tipo | Decorador | Primeiro parâmetro | Uso |
|------|-----------|--------------------|-----|
| De instância | *(nenhum)* | `self` | Opera sobre o estado do objeto |
| De classe | `@classmethod` | `cls` | Opera sobre a classe (ex.: construtores alternativos) |
| Estático | `@staticmethod` | *(nenhum)* | Função organizada dentro da classe |

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Executar `class` | Interpretador | Cria um **objeto de classe** (instância de `type`) e o associa ao nome |
| `ContaCorrente("Ana")` | `type.__call__` | Chama `__new__` (cria) e depois `__init__` (inicializa) |
| Escrever `__init__` | O programador | Define o estado inicial; deve devolver `None` |
| Objeto sem referências | CPython (contagem de referências) | Chama `__del__` e libera a memória |
| Ciclos de referência | *Garbage collector* | Pode acionar o finalizador mais tarde |
| Acessar `obj.atributo` | Interpretador | Procura na instância, depois na classe, depois nas classes pai |

---

## 💻 Exemplos Práticos

### Exemplo 1: Saque com validação

```python
class Conta:
    LIMITE_SAQUE = 1000

    def __init__(self, saldo=0):
        self.saldo = saldo

    def sacar(self, valor):
        if 0 < valor <= self.saldo and valor <= self.LIMITE_SAQUE:
            self.saldo -= valor
            return True
        return False

c = Conta(800)
print(c.sacar(300), c.saldo)    # True 500
print(c.sacar(900), c.saldo)    # False 500
```

### Exemplo 2: Agrupar dados e comportamento de uma análise

```python
class Serie:
    def __init__(self, valores):
        self.valores = list(valores)

    def media(self):
        return sum(self.valores) / len(self.valores)

s = Serie([10, 20, 30])
print(s.media())   # 20.0
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Chamar `__init__` de "construtor" | Quem **cria** é o `__new__`; `__init__` só inicializa | Usar "inicializador" quando precisar de rigor |
| Esperar que `del x` destrua o objeto | `del` remove só o **nome** | Lembrar que o objeto vive enquanto houver referências |
| Usar `__del__` para fechar arquivos/conexões | Execução não garantida em todos os cenários | `with` ou `try/finally` |
| `return` em `__init__` com valor | `TypeError: __init__() should return None` | Não retornar nada |
| Esquecer o `self` na definição do método | O Python passa a instância automaticamente | `def metodo(self, ...)` |
| Atributo de classe mutável (`[]`, `{}`) | É compartilhado entre **todas** as instâncias | Criar em `__init__` com `self.` |
| Achar que atributo de classe "não pode ser alterado" | Compartilhado não é imutável | `Classe.atributo = valor`; para constante, convenção `MAIÚSCULAS` ou `typing.Final` |
| `a.taxa = 0.05` achando que muda para todos | Atribuir pela instância cria um atributo **novo** nela | Atribuir pela classe (`Conta.taxa = ...`) |
| Dois objetos "compartilhando" a mesma lista recebida | O atributo guarda a **referência**, e não uma cópia | `list(itens)` ou `.copy()` na entrada |
| `__constructor__`, `__destructor__`, `init` | Não existem ou não têm significado | `__init__` e `__del__` |
| Achar que a POO é obrigatória | O Python é multiparadigma | Usar classes quando houver estado e comportamento relacionados |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Classes para estado + comportamento relacionados.** *Contexto:* em scripts curtos de análise de dados, funções costumam bastar; criar classes sem necessidade adiciona complexidade.
- **Nomes de classe em `CapWords`** (PEP 8), conforme `01-03-convencoes-de-nomenclatura-pep8.md`.
- **Inicializar todos os atributos em `__init__`**, para o objeto nascer completo.
- **Evitar `__del__`** como mecanismo de limpeza.
- Python permite adicionar atributos depois da criação (`obj.apelido = "A"`), exceto com `__slots__`. Isso é flexível, mas pode esconder erros de digitação.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Algum atributo de classe mutável deveria ser de instância?
- [ ] Há `__del__` fazendo limpeza de recursos?
- [ ] A classe é realmente necessária, ou uma função resolveria?
- [ ] Todos os atributos são definidos em `__init__`?
- [ ] O nome da classe segue `CapWords`?

---

## 📝 Perguntas de Fixação

**1.** Qual método é executado quando uma nova instância da classe é criada?

a) `__constructor__`  b) `__init__`  c) `init`  d) `del`  e) `__del__`

<details>
<summary>Ver resposta</summary>

**Resposta: b)** `__init__`

**Por quê:** o `type.__call__` aciona `__new__` (cria) e `__init__` (inicializa). **Por que as outras caem:** a) não existe; c) é um nome comum; d) é instrução; e) roda na destruição.

</details>

**2.** Programação orientada a objetos é um recurso especial da linguagem Python. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.** A POO é um **paradigma** presente em várias linguagens, e o Python o suporta (entre outros).

</details>

**3.** Qual método é executado quando uma instância da classe é destruída?

a) `__destructor__`  b) `del`  c) `__init__`  d) `init`  e) `__del__`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `__del__`

**Por quê:** é o finalizador. `del` é uma instrução que remove o nome, e só leva à destruição se era a última referência.

</details>

**4.** Classes definem características e comportamentos de um objeto. O objeto representa uma instância concreta da classe. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Rigor técnico:** em Python, a própria classe também é um objeto (instância de `type`).

</details>

**5.** Atributos de instância são diferentes para cada objeto (cada objeto tem uma cópia). (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Por quê:** ficam em `obj.__dict__`, um por instância, em geral criados em `__init__`.
**Rigor técnico:** "cópia" é simplificação. Cada objeto tem sua própria **associação** nome → valor, mas, se receber um objeto mutável, o guarda por **referência** (e pode compartilhá-lo com outros).

</details>

**6.** Atributos de classe são compartilhados entre os objetos e não podem ser alterados. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.**

**Por quê:** a primeira parte está certa (são compartilhados), mas a segunda está errada: podem ser alterados, pela classe (`Conta.taxa = 0.02`). Atribuir pela instância cria um atributo novo nela, sem alterar o da classe.

</details>

---

## 🧠 Resumo Rápido

- Classe = molde; objeto = instância concreta com estado próprio.
- `__new__` cria, `__init__` inicializa, `__del__` finaliza (sem garantia).
- `del` remove um nome, e não necessariamente o objeto.
- POO é um paradigma; Python é multiparadigma e tudo é objeto.
- Atributo de classe é compartilhado; atributo de instância é por objeto (`obj.__dict__`).
- Atributo de classe **pode** ser alterado (pela classe); atribuir pela instância cria outro atributo.
- Objeto mutável recebido em `__init__` é guardado por referência, e não copiado.

---

## 🔗 Referências e Próximos Passos

- Classes: https://docs.python.org/3/tutorial/classes.html
- Modelo de dados (métodos especiais): https://docs.python.org/3/reference/datamodel.html
- Próxima aula: `03-02-heranca.md`