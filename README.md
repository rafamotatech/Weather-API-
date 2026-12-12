# 🌦️ Weather API — Monitoramento Climático

Aplicação web para monitoramento das condições climáticas em São Paulo, desenvolvida com Python, Flask e integração com a API Open-Meteo.

O projeto consome dados meteorológicos em tempo real, apresenta as informações em um dashboard interativo e mantém um histórico para análise estatística.

## 📸 Funcionalidades

- Consulta de dados meteorológicos em tempo real.
- Exibição de temperatura atual e sensação térmica.
- Monitoramento de umidade e velocidade do vento.
- Probabilidade de chuva com classificação automática:
  - Baixa
  - Moderada
  - Alta
- Armazenamento do histórico meteorológico em Excel.
- Cálculo de estatísticas:
  - Temperatura média, máxima e mínima.
  - Umidade média, máxima e mínima.
  - Velocidade média, máxima e mínima do vento.
  - Sensação térmica média, máxima e mínima.
  - Total de registros.
- Dashboard responsivo para diferentes tamanhos de tela.
- Tratamento de erros de conexão e respostas inválidas da API.

## 🛠️ Tecnologias utilizadas

**Backend**

- Python
- Flask
- Requests
- Pandas

**Frontend**
- HTML5
- CSS3
- JavaScript

**API e armazenamento**
- Open-Meteo API
- Excel (.xlsx)

## 📂 Estrutura do projeto

```text
weather_api/
│
├── app.py
├── main.py
├── exibicao.py
├── boletim_clima_corrigido.xlsx
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── script.js
│
└── README.md
```

## ⚙️ Como executar o projeto

**1. Clone o repositório**

```bash
git clone https://github.com/rafamotatech/weather-api.git
```

**2. Entre na pasta**

```bash
cd weather-api
```

**3. Instale as dependências**

```bash
py -m pip install flask requests pandas openpyxl
```

**4. Execute a aplicação**

```bash
py app.py
```

**5. Acesse no navegador**

```text
http://127.0.0.1:5000
```

## 🌐 API utilizada

Os dados meteorológicos são obtidos por meio da [Open-Meteo API](https://open-meteo.com/).

Localização configurada: São Paulo — SP.

## 📚 Conhecimentos aplicados

Durante o desenvolvimento, foram trabalhados conceitos de:

- Consumo e integração de APIs REST.
- Requisições HTTP e tratamento de exceções.
- Manipulação e validação de dados.
- Organização de código em módulos Python.
- Desenvolvimento de aplicações web com Flask.
- Comunicação entre frontend e backend utilizando JSON.
- Manipulação de dados com Pandas.
- Persistência de dados em planilhas Excel.
- Criação de interfaces responsivas.

## 👨‍💻 Autor

**Rafael Santana Mota**

Estudante de Análise e Desenvolvimento de Sistemas, com interesse em Engenharia de Software, Backend, Python, APIs e automação.

- GitHub: [@rafamotatech](https://github.com/rafamotatech)
- LinkedIn: [Rafael Mota](https://www.linkedin.com/in/rafael-mota-6bb07628b)
