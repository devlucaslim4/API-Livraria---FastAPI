# 📚 API Livraria - FastAPI

API REST desenvolvida com Python e FastAPI para gerenciamento de livros em uma biblioteca fictícia.

## 🚀 Tecnologias

- Python
- FastAPI
- Pydantic
- Uvicorn
- JSON
- Swagger
- Postman

## 📌 Funcionalidades

- Cadastrar livros
- Listar livros
- Buscar livro por índice
- Atualizar informações
- Persistir dados em arquivo JSON

## ▶️ Como executar

### Instalar dependências

```bash
pip install fastapi uvicorn
```

### Executar aplicação

```bash
uvicorn main:app --reload
```

## 📖 Documentação

Swagger:

```txt
http://127.0.0.1:8000/docs
```

ReDoc:

```txt
http://127.0.0.1:8000/redoc
```

## 🔗 Rotas

| Método | Endpoint | Descrição |
|----------|----------|----------|
| GET | / | Página inicial |
| GET | /list-book | Lista todos os livros |
| GET | /list-book-by-index/{index} | Busca livro por índice |
| POST | /add-book | Adiciona um livro |
| PUT | /update-book/{index} | Atualiza um livro |

## 🎯 Objetivo

Este projeto foi desenvolvido para praticar conceitos de APIs REST utilizando FastAPI, validação de dados com Pydantic, persistência de dados em JSON e documentação automática com Swagger.

