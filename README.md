# Desafio de Automação Digital: Gestão de Peças, Qualidade e Armazenamento

## Descrição do Projeto

Este projeto foi desenvolvido em Python com o objetivo de simular um sistema de automação digital para controle de produção e qualidade de peças em uma linha de montagem industrial.

O sistema recebe os dados de cada peça produzida e verifica automaticamente se ela está aprovada ou reprovada com base em critérios de qualidade pré-definidos. Além disso, as peças aprovadas são armazenadas em caixas com capacidade máxima de 10 unidades, e o sistema gera relatórios consolidados ao final.

---

## Regras de Aprovação das Peças

Uma peça será **aprovada** apenas se atender a todos os critérios abaixo:

- **Peso** entre **95g e 105g**
- **Cor** igual a **azul** ou **verde**
- **Comprimento** entre **10cm e 20cm**

Caso um ou mais critérios não sejam atendidos, a peça será **reprovada**, e o sistema mostrará os motivos da reprovação.

---

## Funcionalidades do Sistema

O programa possui um menu interativo com as seguintes opções:

1. **Cadastrar nova peça**
2. **Listar peças aprovadas/reprovadas**
3. **Remover peça cadastrada**
4. **Listar caixas fechadas**
5. **Gerar relatório final**
0. **Sair**

---

## Como o Sistema Funciona

### Cadastro de peças
O usuário informa:
- ID da peça
- Peso
- Cor
- Comprimento

O sistema verifica se o ID já existe e impede duplicidade.

### Validação automática
Após o cadastro, o sistema analisa os dados da peça e define se ela está:
- **Aprovada**
- **Reprovada**

Se a peça for reprovada, o sistema exibe os motivos.

### Armazenamento em caixas
As peças aprovadas são colocadas em uma **caixa atual**.

Quando a caixa atinge **10 peças**, ela é automaticamente:
- fechada
- armazenada na lista de caixas fechadas
- substituída por uma nova caixa vazia

### Remoção de peças
O sistema permite remover uma peça pelo ID.

Quando uma peça aprovada é removida, as caixas são reorganizadas automaticamente para manter a consistência dos dados.

### Relatório final
O relatório final informa:
- total de peças aprovadas
- total de peças reprovadas
- quantidade de caixas utilizadas
- quantidade de peças na caixa atual
- motivos de reprovação com quantidade de ocorrências

---

## Estrutura do Código

As principais funções utilizadas no sistema são:

- `validar_peca()` → valida peso, cor e comprimento
- `id_ja_existe()` → verifica se o ID já foi cadastrado
- `armazenar_em_caixa()` → adiciona peças aprovadas à caixa atual
- `reorganizar_caixas()` → reorganiza as caixas após remoção
- `cadastrar_peca()` → realiza o cadastro da peça
- `listar_pecas()` → mostra peças aprovadas e reprovadas
- `remover_peca()` → remove uma peça pelo ID
- `listar_caixas_fechadas()` → exibe caixas completas
- `gerar_relatorio_final()` → gera o resumo geral
- `main()` → executa o menu principal

---

## Como Executar o Programa

### Requisitos
- Python instalado no computador
- VS Code ou outro editor de código

### Passo a passo
1. Abra a pasta do projeto no VS Code.
2. Salve o código no arquivo `main.py`.
3. Abra o terminal.
4. Execute o programa com um dos comandos abaixo:

```bash
python main.py
```

ou, no Windows:

```bash
py main.py
```

5. O menu será exibido no terminal.
6. Digite a opção desejada e pressione Enter.

---

## Exemplo de Execução

### Exemplo 1 – Peça aprovada

**Entrada:**
```text
Escolha uma opção: 1
Digite o ID da peça: P1
Digite o peso da peça: 100
Digite a cor da peça: azul
Digite o comprimento da peça: 15
```

**Saída:**
```text
Peça P1 APROVADA e armazenada.
```

---

### Exemplo 2 – Peça reprovada

**Entrada:**
```text
Escolha uma opção: 1
Digite o ID da peça: P2
Digite o peso da peça: 110
Digite a cor da peça: vermelho
Digite o comprimento da peça: 25
```

**Saída:**
```text
Peça P2 REPROVADA.
Motivos:
- Peso fora da faixa permitida (95g a 105g)
- Cor inválida (apenas azul ou verde)
- Comprimento fora da faixa permitida (10cm a 20cm)
```

---

### Exemplo 3 – Caixa fechada automaticamente

**Situação:**
Após cadastrar 10 peças aprovadas.

**Saída:**
```text
Caixa fechada com 10 peças. Nova caixa iniciada.
```

---

### Exemplo 4 – Relatório final

**Saída esperada:**
```text
--- RELATÓRIO FINAL ---
Total de peças aprovadas: 9
Total de peças reprovadas: 1
Quantidade de caixas utilizadas: 0
Peças na caixa atual (ainda não fechada): 9

Motivos de reprovação:
- Peso fora da faixa permitida (95g a 105g): 1 ocorrência(s)
- Cor inválida (apenas azul ou verde): 1 ocorrência(s)
- Comprimento fora da faixa permitida (10cm a 20cm): 1 ocorrência(s)
```

---

## Tecnologias Utilizadas

- **Python**
- Estruturas condicionais (`if`, `else`)
- Estruturas de repetição (`while`, `for`)
- Funções
- Listas
- Dicionários

---

## Objetivo Acadêmico

Este projeto foi desenvolvido para aplicar conceitos de **Algoritmos e Lógica de Programação** em um problema prático simulado da área industrial, envolvendo:
- validação de dados
- tomada de decisão
- organização lógica
- automação de processos
- geração de relatórios

---

## Autor

**Daniel**

