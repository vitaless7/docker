# Docker + Streamlit

## Objetivo

Este projeto demonstra como:

- Criar uma imagem Docker com `Dockerfile`;
- Gerenciar dependências com Poetry;
- Executar uma aplicação Streamlit dentro de um container;
- Expor portas do container para acessar a aplicação pelo navegador.

## Tecnologias

- Python 3.12
- Docker
- Poetry
- Streamlit

## Como executar

### Construir a imagem

```bash
docker build -t minha-imagem .
```

### Executar o container

```bash
docker run -d -p 8501:8501 --name meu-streamlit minha-imagem
```

### Acessar a aplicação

Abra o navegador em:

```
http://localhost:8501
```

## Estrutura do projeto

```
.
├── app.py
├── Dockerfile
├── pyproject.toml
├── poetry.lock
└── README.md
```
