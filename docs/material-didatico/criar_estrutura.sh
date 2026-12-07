#!/usr/bin/env bash
# Cria o esqueleto de arquivos a partir do template. Não sobrescreve arquivos existentes.
set -euo pipefail
T="templates/template-aula.md"
criar() { mkdir -p "$(dirname "$1")"; [ -e "$1" ] || cp "$T" "$1"; }

while read -r f; do criar "$f"; done << 'LISTA'
01-fundamentos/01-01-ambiente-e-primeiros-passos.md
01-fundamentos/01-02-linguagem-sintaxe-variaveis-e-tipos.md
01-fundamentos/01-03-convencoes-de-nomenclatura-pep8.md
01-fundamentos/01-04-operadores.md
01-fundamentos/01-05-estruturas-condicionais-e-repeticao.md
01-fundamentos/01-06-manipulacao-de-strings.md
02-estruturas-de-dados-e-funcoes/02-01-listas.md
02-estruturas-de-dados-e-funcoes/02-02-tuplas.md
02-estruturas-de-dados-e-funcoes/02-03-conjuntos-sets.md
02-estruturas-de-dados-e-funcoes/02-04-dicionarios.md
02-estruturas-de-dados-e-funcoes/02-05-funcoes.md
02-estruturas-de-dados-e-funcoes/02-06-colecoes-avancadas-e-biblioteca-padrao.md
03-programacao-orientada-a-objetos/03-01-introducao-a-poo.md
03-programacao-orientada-a-objetos/03-02-heranca.md
03-programacao-orientada-a-objetos/03-03-encapsulamento.md
03-programacao-orientada-a-objetos/03-04-polimorfismo.md
03-programacao-orientada-a-objetos/03-05-interfaces-e-classes-abstratas.md
04-arquivos-erros-e-qualidade/04-01-arquivos-e-dados-externos.md
04-arquivos-erros-e-qualidade/04-02-tratamento-de-excecoes-e-depuracao.md
04-arquivos-erros-e-qualidade/04-03-modulos-pacotes-e-ambientes-virtuais.md
04-arquivos-erros-e-qualidade/04-04-boas-praticas-testes-e-otimizacao.md
05-python-avancado-e-integracoes/05-01-expressoes-regulares-regex.md
05-python-avancado-e-integracoes/05-02-iteradores-geradores-e-decoradores.md
05-python-avancado-e-integracoes/05-03-requisicoes-http-e-apis-rest.md
05-python-avancado-e-integracoes/05-04-integracao-com-bancos-de-dados.md
05-python-avancado-e-integracoes/05-05-programacao-assincrona-e-concorrencia.md
06-dados-automacao-e-visualizacao/06-01-bibliotecas-essenciais-para-dados.md
06-dados-automacao-e-visualizacao/06-02-processamento-e-limpeza-de-dados.md
06-dados-automacao-e-visualizacao/06-03-automacao-de-processos-e-analises.md
06-dados-automacao-e-visualizacao/06-04-visualizacao-de-dados.md
LISTA
echo "Estrutura criada."
