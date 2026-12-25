# 3.3 - Encapsulamento

> **Módulo:** 3 - Programação Orientada a Objetos | **Nível:** Intermediário | **Tempo estimado:** 1h
> **Pré-requisitos:** `03-02-heranca.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-18

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Definir encapsulamento e diferenciá-lo de polimorfismo.
- Aplicar as convenções `_nome` e `__nome` e explicar o que cada uma garante.
- Criar atributos gerenciados com `@property`, com validação e somente leitura.
- Explicar por que o Python não tem `private` de verdade.

---

## 📖 Conceito e Teoria

**Encapsulamento** é agrupar dados e comportamentos na mesma estrutura (a classe) e **controlar o acesso ao estado interno**, expondo uma interface pública e escondendo os detalhes de implementação.

> Atenção: "o mesmo nome de função, com assinaturas diferentes, usado para tipos diferentes" **não** é encapsulamento. Isso descreve **polimorfismo** (veja `03-04-polimorfismo.md`).

### Convenções de acesso

Por padrão, **tudo é público** em Python. O controle é feito por **prefixos no nome**:

| Convenção | Exemplo | Significado | Quem faz valer |
|-----------|---------|-------------|----------------|
| Sem prefixo | `nome` | Público: faz parte da interface | Ninguém restringe |
| Um underscore | `_nome` | Uso **interno** (não público) | **Só convenção** (PEP 8); time e linters cobram |
| Dois underscores | `__nome` | Interno, com *name mangling* | O **interpretador** renomeia para `_Classe__nome` |

```python
class Pessoa:
    def __init__(self):
        self.nome = "Ana"        # público
        self._cpf = "123"        # interno (convenção)
        self.__idade = 30        # name mangling

p = Pessoa()
print(p.nome)                    # Ana
print(p._cpf)                    # 123: funciona, mas é desaconselhado
print(p._Pessoa__idade)          # 30: ainda acessível
try:
    print(p.__idade)
except AttributeError:
    print("AttributeError")      # o nome original não existe mais
```

**Vocabulário.** Os materiais divergem. Alguns chamam `_nome` de "protegido" e `__nome` de "privado"; outros tratam `_nome` como "privado". A PEP 8 não usa *protected/private*: fala em nomes **públicos** e **não públicos**. **Neste curso, as questões consideram dois níveis: público e privado** (o underscore inicial indica o que é privado). O nível "pacote" não existe em Python.

### Atributos gerenciados com `@property`

O `property` faz o atributo parecer simples (`obj.saldo`, sem parênteses), mas leitura e escrita passam por métodos:

```python
class Conta:
    def __init__(self, saldo):
        self._saldo = saldo

    @property
    def saldo(self):                 # getter
        return self._saldo

    @saldo.setter
    def saldo(self, valor):          # setter com validação
        if valor < 0:
            raise ValueError("saldo não pode ser negativo")
        self._saldo = valor

c = Conta(100)
c.saldo = 150
print(c.saldo)                       # 150
try:
    c.saldo = -5
except ValueError as e:
    print(e)                         # saldo não pode ser negativo
```

**Somente leitura** (sem setter) e **valor calculado**:

```python
class Circulo:
    def __init__(self, raio):
        self.raio = raio

    @property
    def area(self):
        return 3.14159 * self.raio ** 2

c = Circulo(2)
print(round(c.area, 2))              # 12.57
try:
    c.area = 1
except AttributeError:
    print("sem setter: somente leitura")
```

| Decorador | Recebe | Gerencia atributo? |
|-----------|--------|--------------------|
| `@property` | `self` | **Sim** |
| `@classmethod` | `cls` | Não (método da classe) |
| `@staticmethod` | nada | Não (função dentro da classe) |

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Cobrar `_nome` | Time, *code review*, linters | `pylint` emite `protected-access` (W0212); o interpretador **não** impede |
| `from modulo import *` | Interpretador | Ignora nomes iniciados com `_` (único efeito embutido) |
| `__nome` na classe | Compilador do CPython | Troca por `_Classe__nome`, evitando colisão em subclasses |
| `obj.saldo` com `property` | Protocolo de **descritor** | Chama `__get__` (getter); em `obj.saldo = x`, chama `__set__` (setter) |
| Property sem setter | Descritor | `AttributeError` na atribuição |

O *name mangling* existe principalmente para **evitar colisão de nomes em subclasses**, e não para segurança.

---

## 💻 Exemplos Práticos

### Exemplo 1: Proteger uma regra de negócio

```python
class ContaCorrente:
    def __init__(self, saldo):
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    def sacar(self, valor):
        if valor > self._saldo:
            raise ValueError("saldo insuficiente")
        self._saldo -= valor

c = ContaCorrente(100)
c.sacar(30)
print(c.saldo)    # 70
```

### Exemplo 2: Valor calculado com cache

```python
from functools import cached_property

class Serie:
    def __init__(self, valores):
        self.valores = valores

    @cached_property
    def media(self):                  # calculada uma vez, depois reaproveitada
        return sum(self.valores) / len(self.valores)

print(Serie([10, 20, 30]).media)      # 20.0
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Achar que existe `private` de verdade | O acesso é por convenção | Tratar como sinal para quem lê |
| Confundir encapsulamento com polimorfismo | Os conceitos se misturam em enunciados | Encapsulamento = esconder/controlar acesso |
| Usar `private_idade`, `!idade` | Não têm significado (`!` é `SyntaxError`) | `_idade` |
| Confundir `idade_` com privado | Underscore **no final** evita conflito com palavras reservadas (`class_`) | `_idade` para interno |
| Achar que `__idade` é inacessível | Só foi renomeado | `_Pessoa__idade` ainda funciona |
| Property sem setter e tentar atribuir | `AttributeError` | Definir o setter se a escrita for permitida |
| Citar `computed`, `getter()` como recursos | Não existem como tal | `property` / `cached_property` |
| Usar `property` em tudo | Complexidade desnecessária | Começar com atributo simples |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Começar com atributos públicos simples** e migrar para `property` só quando surgir validação ou cálculo: a sintaxe de acesso não muda para quem usa a classe.
- **`_nome` como padrão** para detalhes internos; reservar `__nome` para evitar colisão em hierarquias. *Contexto:* em bibliotecas de análise de dados, atributos com `_` não fazem parte da interface pública e podem mudar sem aviso.
- **Documentar a interface pública** (docstrings) em vez de depender só de prefixos.
- **`cached_property`** quando o cálculo for caro e o resultado não mudar. *Contexto:* se os dados de origem mudam, o cache fica desatualizado.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Atributos que precisam de validação usam `property` com setter?
- [ ] O código acessa `_atributos` de **outras** classes ou bibliotecas?
- [ ] `__nome` está sendo usado como se fosse segurança?
- [ ] Há getters/setters no estilo `get_x()`/`set_x()` onde `property` seria mais idiomático?

---

## 📝 Perguntas de Fixação

**1.** "Encapsulamento significa o mesmo nome de função (mas assinaturas diferentes) sendo usado para tipos diferentes." (Verdadeiro/Falso)

<details>
<summary>Ver resposta</summary>

**Resposta: Falso.** A frase descreve polimorfismo. Encapsulamento é agrupar dados e comportamentos e controlar o acesso ao estado interno.

</details>

**2.** Qual método utilizamos para criar atributos gerenciados em Python?

a) Python não possui atributos gerenciados  b) `classmethod`  c) `property`  d) `staticmethod`  e) `computed`

<details>
<summary>Ver resposta</summary>

**Resposta: c)** `property`

**Por quê:** é um descritor que intercepta leitura, escrita e remoção.

</details>

**3.** Qual convenção utilizamos para definir que o atributo e/ou método é privado?

a) Não existe convenção  b) Iniciar o nome com underline, ex.: `_idade`, `_cadastrar_usuario()`  c) Iniciar com a palavra `private`  d) Iniciar com `!`  e) Terminar o nome com underline

<details>
<summary>Ver resposta</summary>

**Resposta: b).** Terminar com underline (e) serve para evitar conflito com palavras reservadas.

</details>

**4.** Por padrão tudo é público em Python, mas considerando as convenções, quais modificadores de acesso podemos utilizar?

a) Apenas público  b) público, pacote e privado  c) público, protegido e privado  d) público, protegido, pacote e privado  e) público e privado

<details>
<summary>Ver resposta</summary>

**Resposta: e)** público e privado (gabarito do curso).

**Nota de vocabulário:** alguns materiais chamam `_nome` de "protegido". Neste curso, vale a leitura de **dois níveis**. O nível "pacote" não existe em Python.

</details>

---

## 🧠 Resumo Rápido

- Encapsulamento = agrupar e controlar o acesso ao estado interno.
- Python não tem `private` de verdade: `_nome` é convenção; `__nome` renomeia para `_Classe__nome`.
- Neste curso: **público e privado**.
- `@property` cria atributo gerenciado; sem setter, é somente leitura.
- `classmethod` e `staticmethod` não gerenciam atributos.

---

## 🔗 Referências e Próximos Passos

- PEP 8, nomes públicos e internos: https://peps.python.org/pep-0008/#designing-for-inheritance
- `property`: https://docs.python.org/3/library/functions.html#property
- Próxima aula: `03-04-polimorfismo.md`