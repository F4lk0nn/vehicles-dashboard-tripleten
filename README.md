# Dashboard de Análise de Anúncios de Veículos

## Sobre o projeto

Este projeto foi desenvolvido como parte do bootcamp de Análise de Dados da TripleTen.

O objetivo é desenvolver um dashboard interativo utilizando Python e Streamlit para explorar dados de anúncios de veículos usados nos Estados Unidos.

## Aplicação online

Acesse o dashboard publicado:

https://vehicles-dashboard-tripleten.onrender.com/

## Funcionalidades

- Visualização da distribuição da quilometragem dos veículos por meio de histogramas.
- Análise da relação entre preço e quilometragem utilizando gráficos de dispersão.
- Interface interativa para exploração dos dados.

## Análise exploratória

O projeto também contém um notebook Jupyter (`notebooks/EDA.ipynb`), desenvolvido com Pandas e Plotly Express, para investigar características da base de dados, valores ausentes, distribuição de preços e relações entre as variáveis.

## Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly Express
- Jupyter Notebook

## Como executar localmente

1. Clone este repositório.
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute o aplicativo:

```bash
streamlit run app.py
```

## Dados

O projeto utiliza o arquivo `vehicles_us.csv`, contendo informações de anúncios de veículos usados.

## Autor

Hérick Mello — Estudante de Análise de Dados | TripleTen.
