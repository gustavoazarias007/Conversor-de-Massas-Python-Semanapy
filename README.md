# Conversor-de-Massas-Python-Semanapy

## Conversor de Massas

## 📌 Sobre o Projeto

O **Conversor de Massas** é um programa desenvolvido em Python que permite converter valores entre diferentes unidades de medida de massa, de maneira simples e prática.

O sistema utiliza o quilograma (kg) como unidade de referência para realizar os cálculos de conversão.

## Funcionalidades

- Conversão entre diferentes unidades de massa.
- Validação das unidades informadas pelo usuário.
- Verificação de valores numéricos.
- Impede a utilização de valores negativos.
- Aceita números com vírgula ou ponto decimal.
- Formatação automática dos resultados.
- Permite realizar várias conversões sem reiniciar o programa.

## Unidades Disponíveis

| Sigla | Unidade |
|:---:|---|
| kg | Quilograma |
| g | Grama |
| t | Tonelada |
| mg | Miligrama |
| lb | Libra |
| oz | Onça |

## ⚙️ Funcionamento do Código

O programa foi organizado em funções para separar as responsabilidades e facilitar a compreensão e manutenção do código.

**1. `FATORES_PARA_KG`**

Armazena os fatores de conversão de cada unidade em relação ao quilograma, utilizado como referência nos cálculos.

**2. `NOMES_UNIDADES`**

Armazena os nomes completos das unidades de medida, associando cada nome à sua respectiva sigla.

**3. `exibir_menu()`**

Apresenta o menu principal com todas as unidades disponíveis para conversão.

**4. `obter_unidade()`**

Solicita ao usuário a unidade de origem e destino, verificando se as siglas informadas são válidas.

**5. `obter_valor()`**

Recebe o valor da massa informado pelo usuário, validando se é um número válido e não negativo.

**6. `converter_massa()`**

Realiza o cálculo da conversão. Primeiro, transforma o valor informado em quilogramas e, em seguida, converte para a unidade desejada.

**7. `formatar_resultado()`**

Formata os valores apresentados, removendo casas decimais desnecessárias e utilizando notação científica quando necessário.

**8. `main()`**

Controla a execução do programa, organizando as etapas de entrada de dados, conversão, apresentação do resultado e opção de realizar uma nova conversão.

## 💻 Tecnologias Utilizadas

- Python 3

## Como Executar

1. Instale o Python 3 em sua máquina.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute o comando:

```bash
python conversor_de_massas.py
```

## 🎯 Objetivo do Projeto

Praticar conceitos fundamentais da programação em Python, como funções, dicionários, estruturas de repetição, condicionais, tratamento de exceções e manipulação de dados numéricos.

---

**Projeto desenvolvido como parte de uma iniciativa de prática e desenvolvimento de habilidades em programação.**
