import streamlit as st

st.set_page_config(page_title="Docker Learning", page_icon="🐳")

st.title("🐳 Docker Learning")

st.markdown("""
## O que aprendi

### 📦 Docker
- Plataforma para criar e executar containers.
- Garante que a aplicação rode da mesma forma em qualquer ambiente.

### 📄 Dockerfile
É um arquivo que contém as instruções para construir uma imagem.

### 🖼️ Imagem
É um "molde" da aplicação contendo:
- Código
- Dependências
- Configurações

### 📦 Container
É uma instância em execução de uma imagem.

### 🔨 Comandos

```bash
docker build -t minha-imagem .
docker run -d -p 8501:8501 minha-imagem
docker ps
docker stop <container>""")