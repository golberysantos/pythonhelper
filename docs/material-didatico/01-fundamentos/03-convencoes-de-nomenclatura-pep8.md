# [03] - Convenções de Nomenclatura e Estilos de Escrita (PEP 8)

> **Módulo:** Fundamentos de Python | **Nível:** Básico | **Tempo estimado:** 1h00
> **Pré-requisitos:** `[02-linguagem-sintaxe-variaveis-e-tipos.md]`

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Diferenciar os principais estilos de escrita de nomes (`snake_case`, `PascalCase`, `UPPER_SNAKE_CASE`, `camelCase` e `kebab-case`).
- Aplicar as convenções oficiais da PEP 8 e da documentação do Python para variáveis, funções, classes, métodos, constantes, módulos e pacotes.
- Evitar conflitos com nomes reservados e funções nativas (*built-ins*) do Python.

---

## 📖 Conceito e Teoria

Em Python, a **PEP 8** (*Style Guide for Python Code*) e a documentação oficial definem padrões de legibilidade para que o código seja fácil de ler e manter por qualquer pessoa da equipe. Mais do que estética, usar o padrão certo comunica a intenção do identificador logo na leitura.

### Principais Estilos de Escrita

* **`snake_case`:** Palavras em minúsculas separadas por sublinhado (`_`). Ex.: `preco_unitario`.
* **`PascalCase` (ou `CapWords`):** Primeira letra de cada palavra em maiúscula, sem separadores. Ex.: `PedidoCompra`.
* **`UPPER_SNAKE_CASE`:** Palavras em maiúsculas separadas por sublinhado (`_`). Ex.: `LIMITE_CONEXOES`.
* **`camelCase`:** Primeira palavra em minúscula e as seguintes com inicial maiúscula. Ex.: `precoUnitario` *(evitado em identificadores padrão do Python, salvo integração com APIs/bibliotecas externas que o exijam)*.
* **`kebab-case`:** Palavras em minúsculas separadas por hífen (`-`). Ex.: `meu-projeto-python` *(usado em repositórios, pastas raiz e argumentos de linha de comando, mas **não** funciona diretamente em `import nome-modulo`)*.

### Sintaxe Básica (Onde Cada Estilo é Esperado)

```python
# Constantes: UPPER_SNAKE_CASE
TAXA_DESCONTO = 0.10

# Variáveis e funções: snake_case
valor_bruto = 200.0

def calcular_valor_final(valor: float, desconto: float) -> float:
    return valor * (1 - desconto)

# Classes e exceções: PascalCase
class CarrinhoCompras:
    def adicionar_item(self, nome_item: str) -> None:
        self.ultimo_item = nome_item