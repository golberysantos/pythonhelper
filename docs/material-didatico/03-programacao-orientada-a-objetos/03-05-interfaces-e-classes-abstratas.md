# 3.5 - Interfaces e Classes Abstratas

> **Módulo:** 3 - Programação Orientada a Objetos | **Nível:** Intermediário | **Tempo estimado:** 1h30
> **Pré-requisitos:** `03-04-polimorfismo.md`
> **Versão do Python considerada:** 3.8+ (`typing.Protocol`) | **Última revisão:** 2026-12-21

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Definir **classe abstrata** e **interface** (contrato) e diferenciá-las.
- Criar classes abstratas com o módulo `abc` (`ABC` e `@abstractmethod`).
- Explicar o que o `abc` garante, e o que **não** garante.
- Escolher entre `abc`, `typing.Protocol` e *duck typing* conforme o contexto.

---

## 📖 Conceito e Teoria

| Conceito | Definição |
|----------|-----------|
| **Classe abstrata** | Classe **incompleta**, feita para ser herdada. Pode misturar métodos abstratos (sem implementação) e concretos |
| **Método abstrato** | Método declarado, mas sem implementação obrigatória na base; **toda subclasse concreta deve implementá-lo** |
| **Interface** | **Contrato**: declara os métodos (o que deve ser feito) e suas assinaturas, sem dizer **como** fazer |

Uma interface "pura" só tem métodos abstratos. Quem **usa** o contrato (uma função, por exemplo) depende só dele, e não da classe concreta, o que sustenta o polimorfismo visto em `03-04-polimorfismo.md`.

### Python não tem a palavra reservada `interface`

O contrato é representado por três mecanismos:

| Mecanismo | Quem verifica | Quando |
|-----------|---------------|--------|
| `abc.ABC` + `@abstractmethod` | **Interpretador** (`TypeError`) | Na **instanciação** |
| `typing.Protocol` | Ferramentas como `mypy` | Na **análise estática** (sem herança) |
| *Duck typing* (sem declaração) | Ninguém | Na **chamada** (`AttributeError`) |

O módulo da biblioteca padrão que dá a base para classes abstratas é o **`abc`** (*Abstract Base Classes*). Não existem módulos padrão chamados `abstract`, `abstractclass` ou `interfaces`. O `zope.interface` é um pacote **de terceiros**.

### Sintaxe Básica

```python
from abc import ABC, abstractmethod

class Relatorio(ABC):                    # classe abstrata
    @abstractmethod
    def gerar(self):                     # abstrato: a subclasse precisa implementar
        ...

    def exportar(self):                  # concreto: herdado normalmente
        return f"exportando {self.gerar()}"

class Vendas(Relatorio):                 # subclasse concreta
    def gerar(self):
        return "vendas"

print(Vendas().exportar())               # exportando vendas
```

### Classe abstrata não pode ser instanciada

```python
from abc import ABC, abstractmethod

class Relatorio(ABC):
    @abstractmethod
    def gerar(self): ...

class Parcial(Relatorio):                # não implementou gerar()
    pass

for cls in (Relatorio, Parcial):
    try:
        cls()
    except TypeError:
        print("TypeError:", cls.__name__)   # Relatorio, Parcial
```

Basta **um** método abstrato pendente para impedir a criação do objeto. Isso vale também para subclasses que implementam só parte do contrato.

### Herdar de `ABC` **não** torna tudo abstrato

Só é abstrato o que está marcado com `@abstractmethod`:

```python
from abc import ABC

class SoHerda(ABC):                      # nenhum método abstrato
    def ola(self):
        return "olá"

print(SoHerda().ola())                   # olá: pode ser instanciada
```

### Propriedades abstratas

A ordem dos decoradores importa: `@property` por **fora**, `@abstractmethod` por **dentro**.

```python
from abc import ABC, abstractmethod

class Documento(ABC):
    @property
    @abstractmethod
    def titulo(self):
        ...

class Contrato(Documento):
    @property
    def titulo(self):
        return "Contrato de serviço"

print(Contrato().titulo)                 # Contrato de serviço
print(Documento.__abstractmethods__)     # frozenset({'titulo'})
```

### Interface como contrato

```python
from abc import ABC, abstractmethod

class Pagamento(ABC):                    # "interface": só contrato
    @abstractmethod
    def pagar(self, valor: float) -> bool: ...

    @abstractmethod
    def estornar(self, valor: float) -> bool: ...

class Cartao(Pagamento):
    def pagar(self, valor: float) -> bool:
        return valor > 0

    def estornar(self, valor: float) -> bool:
        return True

def cobrar(meio: Pagamento, valor: float) -> bool:   # depende só do contrato
    return meio.pagar(valor)

print(cobrar(Cartao(), 50))              # True
```

### Contrato sem herança: `typing.Protocol`

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Falante(Protocol):
    def falar(self) -> str: ...

class Cachorro:                          # não herda de Falante
    def falar(self) -> str:
        return "Au"

class Mudo:
    pass

print(isinstance(Cachorro(), Falante), isinstance(Mudo(), Falante))   # True False
```

O `mypy` aceita passar `Cachorro()` onde se espera `Falante` e recusa `Mudo()`. Em tempo de execução, sem o `mypy`, o erro só aparece na chamada (`AttributeError`). O `isinstance` com `@runtime_checkable` só confere a **presença** dos métodos.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Criar a classe filha de `ABC` | Metaclasse `ABCMeta` | Percorre o corpo, reúne os `@abstractmethod` e guarda em `__abstractmethods__` |
| Instanciar | `object.__new__` | Se `__abstractmethods__` não estiver vazio, levanta `TypeError` |
| Implementar os métodos | **A subclasse** (programador) | Sobrescreve os abstratos para tornar a classe concreta |
| Comparar **assinaturas** | **`mypy`/`pyright`** | O `abc` confere apenas **nomes**, e não parâmetros nem tipos |
| Checar `Protocol` | Ferramentas estáticas | Verificam a estrutura sem exigir herança |

### O que o `abc` garante, e o que não garante

```python
from abc import ABC, abstractmethod

class Pagamento(ABC):
    @abstractmethod
    def pagar(self, valor): ...

class Cartao(Pagamento):
    def pagar(self):                     # esqueceu o parâmetro "valor"
        return True

c = Cartao()                             # criou sem erro
try:
    c.pagar(10)                          # TypeError só na chamada
except TypeError:
    print("TypeError só na chamada")
```

O `abc` garante que os **nomes** foram implementados. Quem aponta a divergência de assinatura é o `mypy` (com *type hints*), antes de executar.

---

## 💻 Exemplos Práticos

### Exemplo 1: Fontes de dados com contrato

```python
from abc import ABC, abstractmethod

class FonteDados(ABC):
    @abstractmethod
    def ler(self) -> list:
        ...

    def total(self):                      # lógica comum, reaproveitada
        return sum(self.ler())

class FonteCsv(FonteDados):
    def ler(self):
        return [1, 2, 3]

class FonteApi(FonteDados):
    def ler(self):
        return [10, 20]

for fonte in (FonteCsv(), FonteApi()):
    print(fonte.total())                  # 6, depois 30
```

### Exemplo 2: Método abstrato com corpo, chamado pela subclasse

```python
from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, msg):
        print(f"[log] {msg}")             # comportamento padrão

class Email(Notificador):
    def enviar(self, msg):
        super().enviar(msg)               # reaproveita o corpo da base
        return "e-mail enviado"

print(Email().enviar("oi"))               # [log] oi, depois e-mail enviado
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Achar que herdar de `ABC` torna tudo abstrato | Só `@abstractmethod` marca | Decorar cada método do contrato |
| Esperar `TypeError` ao **definir** a classe | A verificação ocorre ao **instanciar** | Testar a instanciação |
| Achar que a classe de `ABC` sem abstratos não instancia | Não há método pendente | Marcar o que deve ser abstrato |
| Esperar que o `abc` valide assinaturas | Só confere nomes | `mypy` + *type hints* |
| Contrato com classe normal + `NotImplementedError` | Só falha **na chamada** | `abc` para falhar na instanciação |
| Ordem errada de `@property` e `@abstractmethod` | `@property` deve ficar por fora | `@property` acima de `@abstractmethod` |
| Procurar `interface`, `abstract`, `abstractclass` | Não existem na linguagem/biblioteca padrão | Módulo `abc` |
| Confundir `zope.interface` com a biblioteca padrão | É pacote de terceiros | Preferir `abc` ou `Protocol` |
| `isinstance` com `Protocol` sem `@runtime_checkable` | `TypeError` | Decorar o protocolo ou evitar `isinstance` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **`ABC`** quando se quer **exigir** a implementação já na instanciação e reaproveitar código comum. *Contexto:* em hierarquias pequenas, a ferramenta pode ser exagero.
- **`Protocol`** quando basta o *duck typing* com checagem estática, sem forçar herança. *Contexto:* exige `mypy`/`pyright` no fluxo do projeto para ter efeito.
- ***Duck typing* puro** em scripts curtos. *Contexto:* o erro de interface incompleta só aparece em execução, o que pode ser tardio em sistemas maiores.
- **Contratos pequenos:** poucos métodos abstratos por classe facilitam a implementação.
- **Contrato com classe normal e `NotImplementedError`** é aceitável como convenção simples, mas **não impõe** nada antes da chamada.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Toda classe que herda de `ABC` tem ao menos um `@abstractmethod`? Do contrário, ela é instanciável.
- [ ] As assinaturas das subclasses batem com as da base? (rodar `mypy`)
- [ ] O contrato foi feito com classe normal e `NotImplementedError`, quando `abc` seria mais seguro?
- [ ] As subclasses foram instanciadas em algum teste, para revelar métodos pendentes?
- [ ] Há `isinstance` em excesso, anulando o benefício do polimorfismo?

---

## 📝 Perguntas de Fixação

**1.** Qual módulo Python fornece a base para definir classes abstratas?

a) `abstract`  b) `zope.interfaces`  c) `abstractclass`  d) `interfaces`  e) `abc`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `abc`

**Por quê:** é o módulo da biblioteca padrão com `ABC`, `ABCMeta` e `@abstractmethod`. `zope.interface` (no singular) é pacote de terceiros; os demais nomes não existem.

</details>

**2.** Python não possui interfaces, então utilizamos classes normais para criar contratos. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.**

**Por quê:** o contrato é feito com classes **abstratas** (`abc`) ou `Protocol`. **Ressalva:** a redação é ambígua. Historicamente, classe normal com `NotImplementedError` serve como contrato por convenção, mas não impõe nada antes da chamada.

</details>

**3.** Uma vez que a classe é filha de `ABC`, todos os seus métodos e propriedades já são abstratos por padrão. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.** Só é abstrato o que for marcado com `@abstractmethod`.

</details>

**4.** Classes abstratas não podem ser instanciadas. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Por quê:** o `TypeError` ocorre quando há método abstrato pendente. **Ressalva:** uma classe que herda de `ABC` sem nenhum `@abstractmethod` pode ser instanciada.

</details>

**5.** O conceito de interface é definir um contrato, onde são declarados os métodos (o que deve ser feito) e suas respectivas assinaturas. (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Verdadeiro.**

**Ressalva:** em Python, o `abc` não compara assinaturas; quem faz isso é o `mypy`.

</details>

---

## 🧠 Resumo Rápido

- Contrato em Python: `abc` (`ABC` + `@abstractmethod`), `typing.Protocol` ou *duck typing*.
- Módulo base: **`abc`**. Não existe a palavra reservada `interface`.
- Só `@abstractmethod` torna um método abstrato; herdar de `ABC` sozinho não basta.
- Classe com método abstrato pendente **não instancia** (`TypeError`, na criação do objeto).
- O `abc` confere **nomes**, e não assinaturas; para isso, `mypy`.
- Classe abstrata pode misturar métodos abstratos e concretos.

---

## 🔗 Referências e Próximos Passos

- Módulo `abc`: https://docs.python.org/3/library/abc.html
- `typing.Protocol`: https://docs.python.org/3/library/typing.html#typing.Protocol
- PEP 3119 (Abstract Base Classes): https://peps.python.org/pep-3119/
- Próximo módulo: `04-01-arquivos-e-dados-externos.md`