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

```

💻 Exemplos Práticos
Exemplo 1: Comparação entre estilos e elementos da linguagem

Mostra como identificar rapidamente o papel de cada nome em um pequeno trecho de código.

```python
# Constante de nível de módulo
VERSAO_PADRAO = "1.0"


class UsuarioSistema:
    """Representa um usuário com atributos e métodos em snake_case."""

    def __init__(self, nome_completo: str, ativo: bool = True) -> None:
        self.nome_completo = nome_completo
        self.ativo = ativo

    def desativar_conta(self) -> None:
        self.ativo = False


def formatar_saudacao(usuario: UsuarioSistema) -> str:
    return f"Olá, {usuario.nome_completo} (v{VERSAO_PADRAO})"


cliente = UsuarioSistema("Ana Paula")
print(formatar_saudacao(cliente))

```
Exemplo 2: Nomes internos (_), nomes reservados e evitar sombreamento

Em Python, não existe palavra-chave private rígida como em outras linguagens. A convenção usa sublinhados para indicar visibilidade e pede cuidado para não sobrescrever funções nativas.

```Python

# Evite: list = [1, 2, 3]  -> sobrescreve a função built-in list()
# Prefira: numeros = [1, 2, 3]
numeros = [1, 2, 3]
total_itens = len(numeros)


class ConexaoBanco:
    def __init__(self, host: str) -> None:
        self.host = host
        self._cursor_ativo = False  # Uso interno por convenção (1 sublinhado)
        self.__chave_interna = "xyz"  # Aplica name mangling (2 sublinhados)

    def _preparar_sessao(self) -> None:
        self._cursor_ativo = True

    def abrir(self) -> None:
        self._preparar_sessao()

```

⚠️ Armadilhas Comuns e Boas Práticas

    Evite: Usar nomes ambíguos como l, O ou I isolados (em muitas fontes, l parece 1 e O parece 0), ou sobrescrever str, list, dict, id, sum e type como nomes de variáveis.

    Prefira: Nomes descritivos no domínio do problema (total_faturas, buscar_cliente_por_id), manter um único idioma consistente por arquivo/projeto e usar snake_case em arquivos .py e pastas de pacotes (relatorios/, dados_clientes.py).


### Por que `__init__` e alguns nomes têm sublinhados (`_`)?

- **Métodos especiais (`__init__`):** Nomes com dois sublinhados no início e no fim (*dunder methods*) são reservados pela linguagem Python para comportamentos automáticos (como `__init__` ao criar um objeto). Use apenas os que existem no Python — não invente os seus.
- **Um sublinhado (`_cursor_ativo`, `_preparar_sessao`):** Indica por convenção que o atributo ou método é de uso interno da classe. Não bloqueia o acesso, mas avisa que não faz parte da interface pública.
- **Dois sublinhados à esquerda (`__chave_interna`):** Ativa o *name mangling*, renomeando internamente o atributo para `_ConexaoBanco__chave_interna` para evitar colisões em subclasses. Não é mecanismo de segurança nem criptografia.



### 🔗 Referências e Aprofundamento

    PEP 8 — Style Guide for Python Code (Naming Conventions)

    Documentação Oficial do Python — Tutorial