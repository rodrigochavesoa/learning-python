# Desafio 01: Fatores primos

**Status:** concluído

## Objetivo

Revisar e refatorar a solução de fatoração prima, aplicando conceitos de engenharia de software para justificar as alterações realizadas.

## 1. Contrato da função

A função `fatores_primos(numero)` recebe um inteiro maior ou igual a 1, excluindo booleanos, e retorna uma lista de fatores primos em ordem crescente, incluindo repetições.

- O número 1 retorna uma lista vazia.
- Zero e números negativos lançam `ValueError`.
- Tipos inadequados lançam `TypeError`.
- Erros de sintaxe, nomes indefinidos e quantidade incorreta de argumentos não fazem parte da validação interna.

### Como utilizar

Com o repositório clonado, abra o terminal na pasta deste desafio e inicie o console interativo do Python:

```bash
python
```

Importe a função e experimente diferentes valores:

```pycon
>>> from fatores import fatores_primos
>>> fatores_primos(630)
[2, 3, 3, 5, 7]
>>> fatores_primos(25)
[5, 5]
>>> fatores_primos(13)
[13]
>>> fatores_primos(1)
[]
```

A função retorna os fatores sem imprimir mensagens. O console interativo exibe automaticamente o resultado. Para sair, digite `exit()`.

## 2. Testes automatizados

| Entrada | Resultado esperado |
|---|---|
| `630` | `[2, 3, 3, 5, 7]` |
| `13` | `[13]` |
| `1` | `[]` |
| `0` e `-630` | `ValueError` |
| `1.5`, `"a"`, `None`, `True` e `False` | `TypeError` |

Foram implementados dez testes com pytest. A validação de tipo foi posicionada antes da validação de valor. Os testes detectaram uma regressão na comparação `numero != int`, corrigida para `type(numero) != int`.

Para executar os testes, dentro da pasta deste desafio:

```bash
python -m pip install pytest
python -m pytest -v test_fatores.py
```

## 3. Avaliação do design

### Clareza dos nomes e da lógica

Mantivemos `numero`, `fatores` e `divisor`. Consideramos renomear `numero` para `restante`, mas não identificamos ganho suficiente. A atribuição aumentada (`numero //= divisor`) reduziu a repetição sem modificar o comportamento.

### Separação de responsabilidades

A validação de tipo e valor permanece na própria função, pois protege seu contrato. A apresentação do resultado e o tratamento de erros para o usuário ficam fora do cálculo. A extração da validação só se justifica diante de reutilização ou complexidade adicional.

**Referência:** *Clean Code in Python*, capítulo 3, p. 74 (KIS — Keep It Simple).

### Coesão e acoplamento

A função apresenta boa coesão: validação, cálculo e retorno contribuem para o mesmo objetivo. Seu acoplamento é baixo, pois não depende de interfaces, arquivos ou serviços externos.

**Referências:** *Fundamentos da Arquitetura de Software*, 2ª ed., capítulo 3; *Clean Code in Python*, capítulo 3, p. 71.

### Modularidade e simplicidade

Mantivemos um módulo de cálculo, sem criar funções ou módulos adicionais sem necessidade. Essa decisão poderá ser revista caso surjam novas responsabilidades, complexidade ou reutilização.

**Referências:** *Fundamentos da Arquitetura de Software*, capítulo 3; *Clean Code in Python*, capítulo 3, p. 74 (KIS e YAGNI).

### Desempenho e disponibilidade

Na versão original, a busca podia percorrer os divisores até o próprio número. A versão otimizada limita a busca à raiz quadrada do valor restante e adiciona o fator primo restante, quando houver.

A complexidade no pior caso, considerando a quantidade de tentativas de divisão e `n` como o valor numérico da entrada, passou de **O(n)** para **O(√n)**.

Benchmark local com o número primo 9.999.991:

| Versão | Tempo de execução |
|---|---:|
| Original | 2,337753 s |
| Otimizada — medição 1 | 0,000583 s |
| Otimizada — medição 2 | 0,000871 s |

**Referência:** BHARGAVA, Aditya. *Entendendo Algoritmos*, 2017, capítulo 1, Notação Big O.

## 4. Refatoração e validação

As alterações realizadas foram justificadas pela clareza do código, pela proteção do contrato e pela eficiência do algoritmo.

**Trade-off:** aceitamos uma condição de parada menos intuitiva e o tratamento do fator restante em troca de uma redução expressiva da quantidade de operações. Os tempos observados são locais e não representam uma garantia de desempenho para todas as entradas.

**Resultado:** dez testes automatizados aprovados após as alterações, além das verificações manuais com 4 e 25.

## Evolução futura

Uma eventual disponibilização por API poderá incluir camadas de serviço, testes de integração, limites de entrada, controle de execução e monitoramento. Essas possibilidades foram discutidas conceitualmente e não fazem parte da implementação atual.

## Referências

- [Desafio de Programação: Python](https://br.linkedin.com/learning/desafio-de-programacao-python), LinkedIn Learning.
- MATTHES, Eric. *Python Crash Course*, 3ª ed., capítulos 7, 8 e 11.
- ANAYA, Mariano. *Clean Code in Python*, capítulo 3.
- RICHARDS, Mark; FORD, Neal. *Fundamentos da Arquitetura de Software*, capítulo 3.
- BHARGAVA, Aditya Y. *Entendendo Algoritmos*, capítulo 1.
