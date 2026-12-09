# 1.1 - Ambiente e Primeiros Passos

> **Módulo:** 1 - Fundamentos | **Nível:** Básico | **Tempo estimado:** 45 min
> **Pré-requisitos:** *Nenhum*
> **Versão do Python considerada:** 3.8+ | **Última revisão:** 2026-12-07

---

## 🎯 Objetivos de Aprendizagem

Ao final desta aula, você será capaz de:
- Executar o interpretador em modo interativo (REPL) e executar scripts.
- Diferenciar `python`, `python arquivo.py`, `python -i`, `python -c` e `python -v`.
- Usar `dir()`, `type()` e `help()` para inspecionar objetos.
- Explicar por que o comando pode ser `python`, `python3` ou `py`, conforme o sistema.

---

## 📖 Conceito e Teoria

O Python é uma linguagem **interpretada**: o programa `python` (no caso do CPython, a implementação de referência) compila o código-fonte para *bytecode* e o executa. Há duas formas principais de usá-lo:

| Modo | Como | Para quê |
|------|------|----------|
| **Interativo (REPL)** | `python` | Testar ideias, inspecionar objetos, explorar bibliotecas |
| **Script** | `python arquivo.py` | Executar um programa completo |

REPL significa *Read-Eval-Print Loop*: o interpretador **lê** uma linha, **avalia**, **imprime** o resultado e **repete**.

### Sintaxe Básica

```bash
python --version        # mostra a versão instalada
python                  # abre o REPL (prompt >>>)
python arquivo.py       # executa o script e encerra
```

```pycon
>>> 2 + 3
5
>>> nome = "Ana"
>>> print(f"Olá, {nome}")
Olá, Ana
>>> exit()
```

Para sair do REPL: `exit()` ou `Ctrl+D` (Linux/macOS) / `Ctrl+Z` e `Enter` (Windows).

### Opções de linha de comando mais usadas

| Comando | O que faz |
|---------|-----------|
| `python` | Abre o REPL |
| `python arquivo.py` | Executa o script e **encerra** |
| `python -i arquivo.py` | Executa o script e **deixa o REPL aberto** com as variáveis dele |
| `python -c "print(1)"` | Executa o código passado como **texto** |
| `python -m modulo` | Executa um módulo como script (ex.: `python -m pdb arquivo.py`) |
| `python -v` | Modo *verbose*: mostra mensagens de importação de módulos |
| `python --debug` | **Não existe** (`unknown option`) |

Com `python -c "print(1)" arquivo.py`, o `arquivo.py` vira apenas um argumento do comando (visível em `sys.argv`), e não um script a executar.

### Inspecionando objetos: `dir()`, `type()` e `help()`

```python
print(type(10))               # <class 'int'>
print("upper" in dir(""))     # True: str tem o método upper
print(dir()[-1])              # último nome do escopo atual (varia)
```

| Função | Retorno |
|--------|---------|
| `dir()` (sem argumento) | **lista de nomes do escopo local atual** (ordenada) |
| `dir(objeto)` | **lista de atributos** válidos do objeto |
| `type(objeto)` | a classe do objeto |
| `help(objeto)` | a documentação do objeto |

`dir()` **não** retorna caminhos de diretório. Para o diretório de trabalho, use `os.getcwd()`; para o local do script, `pathlib.Path(__file__).parent`.

---

## ⚙️ Como Funciona por Dentro (Quem Faz o Quê)

| Etapa | Responsável | O que acontece |
|-------|-------------|----------------|
| Ler a linha no REPL | Interpretador (com `stdin` em terminal) | Lê, avalia, imprime e repete |
| Compilar o código | Compilador do CPython | Gera *bytecode* (e pode guardá-lo em `__pycache__`) |
| Executar o bytecode | Máquina virtual do CPython | Interpreta as instruções |
| `-i` manter o REPL | Interpretador | Após o script, entra no REPL no **mesmo namespace global** (equivale a definir `PYTHONINSPECT`) |
| `dir(obj)` | `obj.__dir__()` | O interpretador chama o método especial e **ordena** o resultado |
| `dir()` sem argumento | Interpretador | Lista os nomes do escopo local atual |

---

## 💻 Exemplos Práticos

### Exemplo 1: Executar o script e inspecionar depois

Arquivo `exemplo.py`:

```python
saldo = 500
juros = 0.02
print("fim do script")
```

```bash
python -i exemplo.py
```

```pycon
fim do script
>>> saldo * (1 + juros)
510.0
>>> type(juros)
<class 'float'>
```

### Exemplo 2: Explorar uma biblioteca antes de usar

```pycon
>>> import math
>>> [n for n in dir(math) if n.startswith("sq")]
['sqrt']
>>> help(math.sqrt)
```

---

## ⚠️ Pegadinhas e Erros Comuns

| Erro / Armadilha | Por que acontece | Como evitar |
|------------------|------------------|-------------|
| `python` não existe ou abre o Python 2 | Em alguns Linux/macOS o comando é `python3` | Conferir com `python --version`; usar `python3` quando necessário |
| No Windows, `python` abre a Microsoft Store | Atalho de instalação | Usar o lançador `py` (`py -i arquivo.py`) ou ajustar o PATH |
| Achar que `-c arquivo.py` abre o REPL | `-c` espera **código** como texto | Usar `-i arquivo.py` |
| `python --debug` | A opção não existe | Depurar com `python -m pdb arquivo.py` |
| Usar `dir()` esperando um caminho | O nome lembra *directory* | `os.getcwd()` / `Path(__file__).parent` |
| Tratar `dir()` como lista exata | A documentação diz que é para **uso interativo** e pode não ser completa | Para introspecção rigorosa, o módulo `inspect` |
| Esperar que o REPL guarde o código | O que se digita não é salvo | Gravar em arquivo `.py` |

---

## 🧭 Boas Práticas (e Quando Não Se Aplicam)

- **Use o REPL para experimentar** e o script para o que deve ser repetido. *Contexto:* em análise de dados, notebooks (Jupyter) cumprem papel parecido com o REPL, com histórico visível.
- **`python -m modulo`** em vez de chamar o arquivo do módulo diretamente: resolve importações a partir do pacote.
- **Confirme a versão** antes de usar recursos recentes (`match/case`: 3.10+; `removeprefix`: 3.9+; `/` em parâmetros: 3.8+).
- **Ambientes virtuais** isolam dependências por projeto (tema de `04-03-modulos-pacotes-e-ambientes-virtuais.md`).

---

## 🤖 Python + IA: O que Conferir no Código Gerado

- [ ] A versão do Python exigida pelo código bate com a instalada?
- [ ] Os comandos sugeridos usam `python` ou `python3` conforme o seu sistema?
- [ ] Para entender um objeto desconhecido, usou `type()`, `dir()` e `help()` no REPL em vez de aceitar a explicação às cegas?
- [ ] O código gerado foi testado em partes no modo interativo?

---

## 📝 Perguntas de Fixação

**1.** Quais comandos podemos usar para executar o interpretador em modo interativo?

a) Nenhuma das alternativas.
b) `python` e `python -c arquivo.py`
c) `python` e `python -i arquivo.py`
d) `python` e `python --debug arquivo.py`
e) `python` e `python -v arquivo.py`

<details>
<summary>Ver resposta</summary>

**Resposta: c)** `python` e `python -i arquivo.py`

**Por quê:** `-i` executa o script e mantém o REPL aberto. **Por que as outras caem:** `-c` executa texto como código; `--debug` não existe; `-v` é *verbose* e encerra após o script.

</details>

**2.** Qual o retorno da função builtin `dir`?

a) Nenhuma das alternativas.
b) O caminho completo do diretório onde o programa está armazenado.
c) Sempre retorna uma lista de atributos válidos para o objeto.
d) Sempre retorna uma lista de nomes no escopo.
e) Sem argumento retorna a lista de nomes no escopo e, com um argumento, retorna uma lista de atributos válidos para o objeto.

<details>
<summary>Ver resposta</summary>

**Resposta: e)**

**Por quê:** os dois comportamentos existem. c) e d) erram no "sempre"; b) confunde com `os.getcwd()`.

</details>

---

## 🧠 Resumo Rápido

- `python` abre o REPL; `python arquivo.py` executa e encerra.
- `python -i arquivo.py` executa o script e **mantém o REPL**.
- `-c` executa texto; `-v` é *verbose*; `--debug` não existe (use `-m pdb`).
- `dir()` sem argumento lista nomes do escopo; `dir(obj)` lista atributos.
- O comando pode ser `python`, `python3` ou `py`: depende do sistema.

---

## 🔗 Referências e Próximos Passos

- Usando o interpretador: https://docs.python.org/3/tutorial/interpreter.html
- Opções de linha de comando: https://docs.python.org/3/using/cmdline.html
- Próxima aula: `01-02-linguagem-sintaxe-variaveis-e-tipos.md`
