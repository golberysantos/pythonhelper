# Guia de Contribuição

Obrigado por colaborar com o **Material Didático de Python**. Este guia define as regras para adicionar aulas, corrigir erros e melhorar o conteúdo sem bagunçar a organização do repositório.

---

## 1. Tipos de contribuição

| Tipo | Exemplo |
|------|---------|
| Nova aula | Criar `05-01-requisicoes-http.md` a partir do template |
| Correção técnica | Código que não roda, informação desatualizada, versão errada do Python |
| Melhoria didática | Exemplo mais claro, nova pegadinha, nova pergunta de fixação |
| Correção de forma | Erro de digitação, link quebrado, formatação |

---

## 2. Estrutura do repositório

```
material-didatico/
├── CONTRIBUTING.md
├── templates/
│   └── template-aula.md
├── 01-fundamentos/
├── 02-estruturas-de-dados-e-funcoes/
├── 03-programacao-orientada-a-objetos/
├── 04-arquivos-erros-e-qualidade/
├── 05-python-avancado-e-integracoes/
└── 06-dados-automacao-e-visualizacao/
```

---

## 3. Convenção de nomes

**Pastas:** `NN-nome-do-modulo` (dois dígitos, minúsculas, hífens).
Exemplo: `02-estruturas-de-dados-e-funcoes/`

**Arquivos:** `MM-II-nome-do-topico.md`, em que `MM` é o número do módulo e `II` o número do item, ambos com dois dígitos.
Exemplo: `02-03-conjuntos-sets.md` (módulo 2, item 3).

Regras:
- Sem acentos, espaços, `ç` ou caracteres especiais no nome do arquivo.
- Sem pontos extras (apenas o `.md` final).
- Dois dígitos garantem a ordenação correta (`01-10` vem depois de `01-09`).

**Título dentro do arquivo:** usa a numeração hierárquica de leitura, como `# 2.3 Conjuntos (sets)`. O número do título é o que o leitor vê. O do arquivo garante a ordem.

> Ao reordenar aulas, renomeie o arquivo **e** ajuste o título e os campos de *Pré-requisitos* e *Próxima aula* nos arquivos afetados.

---

## 4. Como adicionar uma nova aula

1. Crie uma *branch*: `git checkout -b aula/02-03-conjuntos-sets`
2. Copie o template:
   `cp templates/template-aula.md 02-estruturas-de-dados-e-funcoes/02-03-conjuntos-sets.md`
3. Preencha **todas** as seções do template. Se uma seção não se aplica, escreva *"Não se aplica"* em vez de apagá-la.
4. Rode a lista de verificação (seção 6).
5. Faça o *commit* seguindo a seção 7.
6. Abra um *Pull Request* descrevendo o que foi adicionado e a fonte do conteúdo.

---

## 5. Padrão de conteúdo

**Estrutura:** siga as seções do `templates/template-aula.md`, na mesma ordem.

**Escrita:**
- Português claro, direto e sem jargão desnecessário.
- Termos técnicos em português com o original entre parênteses na primeira ocorrência (ex.: *fatiamento (slicing)*).
- Nomes de funções, métodos e variáveis em `código`.

**Código:**
- Todo exemplo deve ser **executável** e conter a saída esperada em comentário ou bloco.
- Siga a PEP 8 (`snake_case`, 4 espaços, `UPPER_CASE` para constantes).
- Informe a versão mínima do Python quando o recurso depender dela (ex.: `match/case`: 3.10+; `removeprefix`: 3.9+; `/` em parâmetros: 3.8+).
- Teste o código antes de publicar.

**Rigor técnico:**
- Separe o que é imposto pela **linguagem**, o que é **convenção** (PEP 8, time) e o que é **ferramenta** (linter, mypy).
- Não transforme uma boa prática contextual em verdade absoluta: registre quando ela não se aplica.
- Diferencie detalhe de implementação do CPython (ex.: *interning* de inteiros) de garantia da linguagem.
- Explique o **mecanismo** (quem faz o quê: interpretador, tokenizer, parser, linter), e não apenas a regra.

**Perguntas de fixação:**
- Alternativas numeradas `a) b) c) d)`.
- Resposta dentro de `<details>`, com justificativa e o motivo de cada alternativa errada cair.

**Referências:** cite a documentação oficial (docs.python.org) e a PEP relacionada. Não copie trechos longos de terceiros: parafraseie e cite a fonte.

---

## 6. Lista de verificação antes do PR

- [ ] O arquivo está na pasta e com o nome corretos (seção 3).
- [ ] O título tem a numeração hierárquica.
- [ ] Todas as seções do template foram preenchidas ou marcadas como *Não se aplica*.
- [ ] Os blocos de código estão fechados e foram executados.
- [ ] A versão mínima do Python está indicada onde necessário.
- [ ] Os campos de *Pré-requisitos* e *Próxima aula* apontam para arquivos existentes.
- [ ] Não há trechos copiados de fontes protegidas.
- [ ] A ortografia foi revisada.

---

## 7. Mensagens de commit

Formato: `tipo(escopo): descrição curta no imperativo`

| Tipo | Uso |
|------|-----|
| `feat` | Nova aula ou seção |
| `fix` | Correção técnica |
| `docs` | Ajuste de texto, formatação, links |
| `refactor` | Reorganização sem mudar o conteúdo |

Exemplos:
- `feat(02-03): adiciona aula de conjuntos`
- `fix(01-04): corrige precedência do operador **`
- `docs(contributing): atualiza convenção de nomes`

---

## 8. Correções e sugestões (Issues)

Para reportar erro ou sugerir melhoria sem editar, abra uma *Issue* contendo:
- **Arquivo e seção** afetados.
- **O que está errado ou pode melhorar.**
- **Fonte** (documentação oficial, PEP) que sustenta a correção, quando houver.

---

## 9. Revisão

Todo PR passa por revisão antes do *merge*. O revisor verifica: precisão técnica, execução dos exemplos, aderência ao template e a lista de verificação da seção 6. Feedback é sempre sobre o conteúdo, de forma construtiva.
