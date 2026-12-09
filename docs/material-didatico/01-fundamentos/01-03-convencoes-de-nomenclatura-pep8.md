# 1.3 - Convenções de Nomenclatura e PEP 8

> **Módulo:** 1 - Fundamentos | **Nível:** Básico | **Tempo estimado:** 40 min
> **Pré-requisitos:** `01-02-linguagem-sintaxe-variaveis-e-tipos.md`
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Escolher o estilo de nome correto para variáveis, constantes, funções e classes segundo a PEP 8.
- Distinguir o que o interpretador **impõe** do que é apenas **convenção** verificada por ferramentas.
- Sinalizar a intenção de imutabilidade de um valor com a convenção de maiúsculas e com `typing.Final`.
- Revisar nomes em código gerado por IA antes de aceitá-lo.

---

## 📖 Conceito e Teoria

A **PEP 8** é o guia de estilo oficial do Python. Ela não é lei da linguagem: o código fora do padrão roda normalmente. Seu valor é a **consistência**: quando todos escrevem nomes do mesmo jeito, o código fica previsível e mais fácil de ler e manter.

Em Python, o **estilo do nome comunica o papel** do objeto:

| Elemento | Estilo | Exemplo |
|----------|--------|---------|
| Variável | `snake_case` | `limite_saque` |
| Função e método | `snake_case` | `calcular_media()` |
| Constante | `UPPER_SNAKE_CASE` | `LIMITE_SAQUE` |
| Classe | `CapWords` (PascalCase) | `ContaCorrente` |
| Módulo (arquivo) | minúsculas, `_` se necessário | `utils_dados.py` |
| Pacote | minúsculas, curto, sem `_` | `analise` |

### Sintaxe Básica

```python
LIMITE_SAQUE = 1000        # constante: intenção de não mudar
saldo_atual = 500          # variável: pode mudar

def calcular_taxa(valor):  # função: snake_case
    return valor * 0.01

class ContaCorrente:       # classe: CapWords
    pass
```

### Constante vs. variável: a mesma coisa, intenções diferentes

O mesmo valor `1000` pode ser nomeado de duas formas, conforme a **intenção**:

```python
LIMITE_SAQUE = 1000   # é uma regra fixa do sistema -> constante
limite_saque = 1000   # é um valor que o programa vai alterar -> variável
```

O que decide é o papel do valor no programa, e não o valor em si.

### Nomes que fogem do padrão

| Nome | Estilo | Por que não serve em Python |
|------|--------|------------------------------|
| `limiteSaque` | camelCase | Padrão de outras linguagens; a PEP 8 não o usa para variáveis |
| `LimiteSaque` | CapWords | Reservado para **classes** |
| `float limite_saque = 1000` | declaração tipada | Sintaxe inválida em Python (`SyntaxError`) |

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Aceitar o identificador | Interpretador (CPython) | Aceita qualquer nome válido (letras, dígitos, `_`; não começa com dígito; não é palavra reservada) |
| Impedir reatribuição de `LIMITE_SAQUE` | **Ninguém** | Python não tem constante de verdade: é uma variável comum |
| Cobrar o estilo (`snake_case`, etc.) | Time, *code review* e linters | `pylint` emite `invalid-name` (C0103); no `flake8` é preciso o plugin `pep8-naming`; no `ruff` ativam-se as regras `N` |
| Cobrar `Final` | Verificadores de tipo (`mypy`, `pyright`) | Apontam reatribuição de nome marcado como `Final`; **não** há checagem em runtime |

> O interpretador não reclama de `limiteSaque`, nem de reatribuir `LIMITE_SAQUE`. Se o padrão importa, é preciso uma **ferramenta** ou uma **regra do time** para cobrá-lo.

### Sinalizando imutabilidade com `typing.Final`

```python
from typing import Final

LIMITE_SAQUE: Final = 1000

LIMITE_SAQUE = 2000   # o programa roda; o mypy/pyright apontam erro
```

Em tempo de execução, nada impede a segunda atribuição. Quem a barra é a análise estática.

---

## 💻 Exemplos Práticos

### Exemplo 1: Conta com limite de saque

```python
LIMITE_SAQUE = 1000

saldo = 1500

def sacar(valor):
    if valor <= LIMITE_SAQUE and valor <= saldo:
        return valor
    return 0

print(sacar(800))   # 800
print(sacar(1200))  # 0
```

### Exemplo 2: Análise de dados

```python
TAXA_IMPOSTO = 0.15          # parâmetro fixo da análise

vendas_brutas = [100.0, 250.0, 80.0]

def aplicar_imposto(valores):
    return [v * (1 - TAXA_IMPOSTO) for v in valores]

vendas_liquidas = aplicar_imposto(vendas_brutas)
```

Nomes como `TAXA_IMPOSTO`, `vendas_brutas` e `aplicar_imposto` dispensam comentário: o nome já diz o papel.

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| Achar que `LIMITE_SAQUE` não pode ser alterada | É convenção, e não regra da linguagem | Usar `Final` + `mypy`, ou apenas confiar no padrão e na revisão |
| Usar `limiteSaque` por hábito de outra linguagem | O camelCase é padrão em outras linguagens | Adotar `snake_case` |
| Usar `LimiteSaque` para variável | CapWords é de classe | Reservar CapWords para `class` |
| Declarar `float limite_saque` | Sintaxe de linguagem tipada | Atribuir direto (`limite_saque = 1000`) ou usar *type hint*: `limite_saque: float = 1000` |
| Sombrear *built-ins* (`list`, `str`, `id`, `max`) | O nome é aceito e apenas oculta o original | Usar sufixo `_`: `lista_`, `id_`, ou um nome mais descritivo |
| Usar palavra reservada (`class`, `def`, `from`) | O interpretador recusa | Sufixo `_`: `class_` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Nomes descritivos:** `saldo_atual` é melhor que `s`. *Contexto:* em laços curtos e matemática, `i`, `j`, `x`, `n` são aceitos.
- **Evitar acentos em identificadores:** `saldo_médio` é válido no Python 3, mas dificulta digitação, busca e compartilhamento. *Contexto:* em material didático em português, alguns times aceitam, e aí vale padronizar.
- **Evitar `l`, `O` e `I` isolados:** confundem-se com `1` e `0`.
- **Prefixo `_`:** `_valor` indica uso interno (convenção, sem imposição pelo interpretador).
- **Comprimento de linha:** a PEP 8 sugere 79 caracteres. *Contexto:* muitos times adotam 88 ou 100 (o `black` usa 88), e isso é aceitável se for consistente.
- **Constantes no nível do módulo:** é onde a convenção de maiúsculas é mais usual.

> A PEP 8 afirma que **consistência com o projeto existente** vale mais que a regra isolada. Se o código já segue outro padrão, seguir o do projeto é preferível.

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] Variáveis e funções estão em `snake_case`?
- [ ] Valores fixos (taxas, limites, caminhos) estão como `CONSTANTE` no topo do módulo, em vez de "números mágicos" soltos?
- [ ] Há nomes genéricos (`data`, `df2`, `temp`, `x1`) que escondem o significado?
- [ ] Algum nome sombreia um *built-in* (`list`, `dict`, `max`, `type`)?
- [ ] Rodou um linter (`pylint`/`ruff`) no resultado?

Código gerado por IA costuma **funcionar**, mas isso não garante que esteja no padrão. Revisar os nomes é parte de entender a análise.

---

## 📝 Perguntas de Fixação

**1.** Seguindo a convenção, qual a melhor forma de declarar a **constante** limite do saque em Python?

a) `float limite_saque = 1000`
b) Nenhuma das alternativas.
c) `LIMITE_SAQUE = 1000`
d) `limiteSaque = 1000`
e) `LimiteSaque = 1000`

<details>
<summary>Ver resposta</summary>

**Resposta: c)** `LIMITE_SAQUE = 1000`

**Por quê:** a PEP 8 recomenda `UPPER_SNAKE_CASE` para constantes. Python não impõe a imutabilidade: quem cobra o padrão são o time e os linters.
**Por que as outras caem:** a) é sintaxe tipada (`SyntaxError`); d) é camelCase; e) é CapWords, reservado a classes; b) a c) está correta.

</details>

**2.** Seguindo a convenção, qual a melhor forma de declarar a **variável** limite do saque em Python?

a) `LIMITE_SAQUE = 1000`
b) Nenhuma das alternativas.
c) `limiteSaque = 1000`
d) `float limite_saque`
e) `limite_saque = 1000`

<details>
<summary>Ver resposta</summary>

**Resposta: e)** `limite_saque = 1000`

**Por quê:** variáveis usam `snake_case` (PEP 8).
**Por que as outras caem:** a) é o padrão de **constante**, e o enunciado pede variável; c) é camelCase; d) é sintaxe tipada e, além disso, a variável só passa a existir quando recebe um valor.

</details>

---

## 🧠 Resumo Rápido

- **Variável e função:** `snake_case`. **Constante:** `UPPER_SNAKE_CASE`. **Classe:** `CapWords`.
- A convenção depende da **intenção** do valor, e não do valor em si.
- Python **não tem constante de verdade**: o interpretador não impede reatribuição.
- Quem cobra o estilo: time, *code review* e linters. Quem cobra `Final`: `mypy`/`pyright`.
- Evite sombrear *built-ins* e palavras reservadas (use sufixo `_`).
- Consistência com o projeto vale mais que a regra isolada.

---

## 🔗 Referências e Próximos Passos

- PEP 8 - Style Guide for Python Code: https://peps.python.org/pep-0008/
- Documentação do `typing.Final`: https://docs.python.org/3/library/typing.html#typing.Final
- Próxima aula: `01-04-operadores.md`
