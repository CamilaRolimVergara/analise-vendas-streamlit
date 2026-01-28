# 📊 Análise de Vendas com Python e Streamlit

Projeto de análise de dados de vendas desenvolvido em Python, utilizando **Pandas** e **Streamlit**, com foco em geração de dados sintéticos, manipulação, análise e visualização de indicadores de negócio.

O projeto simula um cenário real de vendas, permitindo explorar métricas como volume de compras, comissão, desempenho por loja e vendedor, além de tabelas dinâmicas interativas.


## 🧩 Funcionalidades

- 🔹 Geração de dados sintéticos de vendas
- 🔹 Leitura e integração de múltiplas tabelas (compras, lojas e produtos)
- 🔹 Dashboard com indicadores gerais de vendas
- 🔹 Filtro de dados por período (data inicial e final)
- 🔹 Identificação automática da principal loja e vendedor
- 🔹 Cálculo de comissão sobre vendas
- 🔹 Tabela dinâmica com métricas configuráveis
- 🔹 Interface interativa com Streamlit


## 🛠️ Tecnologias Utilizadas

- Python
- Pandas
- Streamlit
- CSV / Excel
- Manipulação de datas (datetime)

## 📊 Principais Scripts

### `gera_dataset.py`
Responsável por gerar dados sintéticos de vendas, lojas e produtos, exportando os arquivos em CSV e Excel.

### `volume_dados.py` ⭐
Dashboard principal com indicadores de vendas:
- Valor total de compras no período
- Quantidade de compras
- Principal loja
- Principal vendedor
- Comissão sobre vendas

### `tb_dinamica.py`
Criação de tabela dinâmica interativa, permitindo análise por diferentes dimensões e métricas.

### `selecionando_colunas.py`
Filtro dinâmico de colunas e valores para exploração dos dados.

### `adicionando_linhas.py`
Interface para inclusão de novas compras diretamente no dataset.

## 👩‍💻 Autora

**Camila Vergara**  
Projeto desenvolvido com foco em aprendizado prático e portfólio para vagas na área de dados.

