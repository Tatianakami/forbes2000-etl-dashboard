📊 Forbes 2000 Companies 2025 – ETL e Dashboard Interativo
🔹 Descrição do Projeto

![Dashboard](./tela.jpg)

Este projeto é um pipeline ETL que processa dados das 2000 maiores empresas de 2025 da Forbes.

O que ele faz:

Extrai os dados do CSV original.

Transforma os dados: limpa, converte valores numéricos, calcula métricas adicionais.

Carrega os dados processados em um novo CSV.

Mostra um dashboard interativo com filtros por setor e gráficos de dispersão, exibindo:

Receita total

Lucro total

Valor de mercado

Comparações entre empresas de diferentes setores

É uma ferramenta para analisar visualmente as maiores empresas do mundo de forma clara e interativa.

![Fluxograma](./visual.png)
🔹 Funcionalidades

Extração de dados do arquivo CSV original.

Transformações:

Limpeza de dados (remoção de vírgulas, conversão para numérico)

Cálculo de receita descontada

Normalização de valores para visualizações

Carregamento dos dados processados em CSV

Dashboard interativo:

Filtros por Setor e Ano

Indicadores resumidos: Total de Empresas, Receita Total, Lucro Total, Valor de Mercado Total

Gráfico de dispersão interativo: Lucro vs Valor de Mercado, com bolinhas proporcionais à Receita

🔹 Estrutura do Projeto
pipeline_ETL_simples/
│
├─ data/                        
│   └─ Forbes_2000_Companies_2025.csv
│
├─ output/                      
│   └─ forbes_2000_processed.csv
│
├─ tests/                       
│   ├─ test_extract.py
│   ├─ test_transform.py
│   └─ test_load.py
│
├─ venv/                       
│
├─ extract.py                   
├─ transform.py                  
├─ load.py                       
├─ main.py                       
├─ dashboard.py                  
└─ inspeção_csv.py               

🔹 Instalação

Clonar o repositório:

git clone 
cd pipeline_ETL_simples


Criar e ativar o ambiente virtual:

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate


Instalar dependências:

pip install -r requirements.txt

🔹 Executando o Pipeline ETL
python main.py


Mensagens exibidas:

Dados extraídos de data/Forbes_2000_Companies_2025.csv
Transformações aplicadas
Dados carregados em output/forbes_2000_processed.csv
Pipeline concluído com sucesso!

🔹 Executando o Dashboard
streamlit run dashboard.py


URL local exibida no terminal (ex.: http://localhost:8504)

Funcionalidades:

Filtro de Setor

Indicadores financeiros resumidos

Gráfico de dispersão interativo: Lucro vs Valor de Mercado

Bolinhas com tamanho proporcional à Receita (size_max controlável)

⚠️ Observação: valores negativos são ignorados ou ajustados para evitar erros no gráfico.

🔹 Fluxograma do Pipeline ETL

🔹 Exemplos de Visualizações (Dashboard)

Indicadores:

Total de empresas: 2000

Receita Total: 52,883.26 B USD

Lucro Total: 6,086.63 B USD

Valor de Mercado Total: 91,283.51 B USD

Gráfico de Dispersão:

Eixo X: Valor de Mercado

Eixo Y: Lucro

Cor: Setor da empresa

Tamanho das bolinhas: Receita

🔹 Testes Unitários

Executar os testes:

pytest -v


Testes:

test_extract.py – valida extração do CSV

test_transform.py – valida transformações e cálculos

test_load.py – valida carregamento do CSV processado

Todos os testes devem passar para garantir integridade do pipeline.

🔹 Dependências Principais

Python 3.13+

pandas

streamlit

plotly

pytest

📝 Desenvolvido por Tatiana Kami