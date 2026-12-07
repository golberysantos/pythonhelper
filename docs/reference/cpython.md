O **CPython** é a implementação de referência oficial da linguagem **Python**, escrita majoritariamente em **C** (com partes em Python e assembly/ferramentas de geração de código). Quando você instala o Python a partir de `python.org` ou de distribuições padrão do sistema operacional, o executável `python` / `python3` que roda é, em regra, o CPython.

Ser a implementação de referência significa que o CPython define na prática o comportamento padrão da linguagem, serve como base para a **C API** usada por bibliotecas nativas (como NumPy, PyTorch e pandas) e recebe primeiro os recursos experimentais e de desempenho definidos nas PEPs (*Python Enhancement Proposals*).

---

## Como o CPython executa o código

Diferentemente de linguagens compiladas diretamente para código de máquina nativo antes da execução, o CPython combina compilação para um formato intermediário com execução sobre uma **máquina virtual baseada em pilha** (*stack-based virtual machine*):

1. **Análise léxica e sintática (*Parsing*):** O código-fonte `.py` é tokenizado e transformado em uma **AST** (*Abstract Syntax Tree*, árvore sintática abstrata).
2. **Compilação para bytecode:** O compilador do CPython percorre a AST e gera **bytecode** — instruções compactas de alto nível voltadas à máquina virtual do Python, e não à CPU física.
3. **Cache em arquivos `.pyc`:** Módulos importados têm seu bytecode serializado em diretórios `__pycache__` (arquivos `.pyc`) com metadados de versão e timestamp/hash, evitando recompilação desnecessária nas próximas execuções.
4. **Execução na PVM (*Python Virtual Machine*):** O *eval loop* lê as instruções de bytecode, cria e manipula **quadros de execução** (*frames*) em uma pilha de avaliação e opera sobre objetos alocados no *heap*.

---

## Modelo de objetos e gerenciamento de memória

No CPython, **tudo é um objeto** derivado da estrutura base `PyObject` (que armazena metadados como tipo e contagem de referências). O gerenciamento de memória combina três camadas:

* **Contagem de referências (*Reference Counting*):** Cada objeto mantém um contador de quantas referências apontam para ele. Quando a contagem chega a zero, a memória do objeto é liberada imediatamente.
* **Coletor de lixo cíclico (*Cyclic Garbage Collector*):** Como a contagem de referências sozinha não libera ciclos (por exemplo, um objeto `A` referencia `B` e `B` referencia `A`), um coletor geracional rastreia contêineres mutáveis e coleta ciclos inacessíveis.
* **Alocadores internos:** Historicamente, o CPython utiliza o **pymalloc** (otimizado para objetos pequenos, tipicamente até 512 bytes, reduzindo fragmentação e chamadas diretas ao alocador do sistema). Em builds *free-threaded* (sem GIL), entra em cena o **mimalloc**, projetado para alocação concorrente entre múltiplas *threads*.

---

## GIL e *Free-Threading* (execução paralela)

Durante décadas, o **GIL** (*Global Interpreter Lock*) foi um cadeado global por interpretador que permitia a apenas uma *thread* executar bytecode Python por vez no mesmo processo. Isso simplificava a segurança de *threads* na contagem de referências e na C API, mas impedia paralelismo real de CPU em *threads* Python puras (enquanto operações bloqueantes de E/S costumavam liberar o GIL e bibliotecas em C podiam liberá-lo manualmente).

A partir do ciclo moderno do Python, a arquitetura evoluiu de forma marcante:

* **Python 3.13 (PEP 703):** Introduziu o build experimental *free-threaded* (`--disable-gil`, frequentemente distribuído como `python3.13t`), usando técnicas como contagem de referências enviesada (*biased reference counting*), contagem diferida (*deferred reference counting*), imortalização de certos objetos e seções críticas por objeto.
* **Python 3.14 (PEP 779):** Promoveu o modo *free-threaded* (`python3.14t`) a **oficialmente suportado** (ainda opcional, mantendo o build padrão com GIL), habilitando também o interpretador adaptativo especializado nesse modo e reduzindo a sobrecarga em código *single-thread*.
* **Python 3.15:** Mantém o build padrão com GIL e o modo *free-threaded* opcional (`python3.15t`), avançando no suporte de ABI estável (`abi3t`) para extensões em C.

---

## Especialização adaptativa e compilador JIT

Para acelerar código Python dinâmico sem perder compatibilidade, o CPython incorporou otimizações graduais em tempo de execução:

* **Especialização adaptativa de bytecode (PEP 659):** Instruções genéricas observam os tipos reais em execução e podem se especializar em versões mais rápidas para casos frequentes (como somas entre inteiros), caindo de volta (*deoptimizing*) se os tipos mudarem.
* **Compilador JIT (PEP 744):** Introduzido a partir do Python 3.13 como recurso **experimental** (desativado por padrão nos builds comuns e controlado por configuração/variáveis de ambiente em builds com suporte), traduz sequências quentes de micro-operações/IR de nível inferior em código de máquina em tempo de execução, ainda em evolução contínua nas versões seguintes.

---

## C API, extensões e outras implementações

A grande força prática do CPython está na sua **C API**, que permite escrever módulos em C, C++, Rust ou Cython com acesso direto a objetos Python. Esse ecossistema sustenta a computação científica, o aprendizado de máquina e a integração com bibliotecas nativas do sistema. Por outro lado, o acoplamento histórico a estruturas internas do CPython torna a C API mais rígida em comparação a interfaces de abstração mais altas (como a *Limited API* / `abi3`).

Outras implementações da linguagem Python existem para cenários específicos:

| Implementação | Base / Alvo principal | Diferencial característico |
| --- | --- | --- |
| **CPython** | C | Implementação de referência, maior compatibilidade com C API e ecossistema padrão. |
| **PyPy** | RPython (compilado para C) | Compilador JIT maduro que acelera bastante cargas longas em Python puro. |
| **MicroPython** | C (foco embarcado) | Subconjunto enxuto com consumo reduzido de RAM/flash para microcontroladores. |
| **Jython / GraalPy** | JVM / GraalVM | Integração nativa com ecossistema Java/JVM e runtimes políglotas. |

---

## Referências bibliográficas

1. **Python Software Foundation.** *The Python Language Reference* e *Python Documentation (Internals, C API, Free-Threading HOWTO e What's New em Python 3.13, 3.14 e 3.15)*. Disponível em: [https://docs.python.org/3/](https://docs.python.org/3/).
2. **Python Enhancement Proposals (PEPs).** *PEP 659 – Specializing Adaptive Interpreter*; *PEP 703 – Making the Global Interpreter Lock Optional in CPython*; *PEP 744 – JIT Compiler*; *PEP 779 – Criteria for supported status for free-threaded Python*. Disponível em: [https://peps.python.org/](https://peps.python.org/).
3. **CPython Source Code Repository.** *cpython (GitHub)*. Diretórios `Python/`, `Objects/`, `Include/` e `Modules/`. Disponível em: [https://github.com/python/cpython](https://github.com/python/cpython).
4. **Shaw, Anthony.** *Your Guide to the CPython Source Code*. Real Python, 2021.
5. **Lutz, Mark.** *Learning Python* e *Programming Python*. O'Reilly Media (abordagens gerais da linguagem e arquitetura de execução/módulos).