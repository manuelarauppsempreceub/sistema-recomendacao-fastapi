Sistema de Recomendação de Filmes com FastAPI e Docker
Disciplina: Desenvolvimento de Sistemas de IA
Base de Dados: MovieLens 100k
Tecnologias: Python, FastAPI, Uvicorn, Docker, pytest
Integrantes: Manuela Raupp e Pedro Aragão

Este projeto implementa um Sistema de Recomendação de Filmes utilizando a base de dados MovieLens 100k, combinando:

- Modelo de recomendação baseado em popularidade
- API REST construída com FastAPI
- Documentação automática via Swagger UI
- Testes unitários e de integração com pytest
- Containerização completa usando Docker e docker-compose
- Scripts de instalação e execução

O projeto atende integralmente aos requisitos definidos no enunciado:

- Desenvolvimento do modelo de recomendação
- Implementação da API com FastAPI
- Documentação automática via Swagger
- Testes unitários e de integração
- Dockerfile + docker-compose
- Repositório organizado para entrega

Estrutura do Projeto

sistema-recomendacao-fastapi/
├── app/
│   ├── __init__.py
│   ├── data_access.py        # Carrega a base MovieLens
│   ├── recommender.py        # Lógica de recomendação
│   └── main.py               # API FastAPI
├── data/
│   ├── u.data
│   └── u.item
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_data_access.py
│   └── test_recommender.py
├── scripts/
│   ├── install.ps1
│   ├── run_local.ps1
│   └── run_docker.ps1
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md

Modelo de Recomendação

O modelo implementado utiliza uma abordagem baseada em popularidade, adequada para MVPs e protótipos.

- Principais decisões de design:

    - Calcular média das avaliações de cada filme

    - Calcular quantidade de avaliações por filme

    - Permitir configurar o mínimo de avaliações (min_ratings)

    - Evitar filmes pouco populares

    - Ordenar por maior média de avaliações e maior número de avaliações (critério de desempate).

- Recomendação por usuário:

    - Recupera os filmes já avaliados pelo usuário

    - Recomenda apenas filmes não assistidos
    
    - Ordena pelos critérios acima.
    
    - Permite configurar quantidade (n) e limite mínimo de avaliações

Como executar LOCALMENTE

1. Criar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\activate

2. Instalar dependências
pip install -r requirements.txt

3. Executar a API
uvicorn app.main:app --reload

4. Acessar a API
- Swagger UI: http://127.0.0.1:8000/docs
- Status da API: http://127.0.0.1:8000/status
- Recomendações: http://127.0.0.1:8000/recomendacoes/top

Como executar com DOCKER

1. Criar/atualizar imagem e subir container
docker compose up --build

2. Acessar a API
- Swagger UI: http://127.0.0.1:8000/docs
O arquivo docker-compose.yml mapeia automaticamente a pasta data/ para dentro do container.

Testes automatizados

O projeto inclui:

- Testes unitários para carregamento da base de dados

- Testes unitários para o modelo de recomendação

- Testes de integração utilizando TestClient do FastAPI

Rodar os testes:
python -m pytest

Saída esperada:
7 passed in X.XXs

Endpoints da API
- GET /status
Retorna o status da aplicação.

- GET /recomendacoes/top
Retorna os filmes mais bem avaliados do sistema.

Parâmetros opcionais:
min_ratings (padrão 50)
n (padrão 10)

- GET /recomendacoes/usuario/{user_id}
Retorna recomendações personalizadas para um usuário.

Parâmetros opcionais:
min_ratings (padrão 20)
n (padrão 10)

- POST /filmes
Cadastra um filme no catálogo (em memória).

Exemplo:

{
  "movieId": 9999,
  "title": "Filme Teste",
  "release_date": "2025-01-01"
}

- POST /usuarios/{user_id}/avaliacoes
Registra uma avaliação do usuário.

Exemplo:

{
  "movieId": 9999,
  "rating": 4.5
}

Documentação adicional

A API utiliza a documentação automática do FastAPI, baseada em:
- OpenAPI (Swagger)
- JSON Schema
- TestClient
- Pydantic Models

A documentação pode ser acessada via:
/docs → Swagger
/redoc → ReDoc

Decisões Técnicas

- FastAPI pela rapidez no desenvolvimento e documentação automática

- MovieLens pela solidez e formato consistente

- Modelo em memória para foco no aprendizado

- Docker para garantir ambiente padronizado

- pytest para garantir mais robustez e validar o sistema

Scripts incluídos

Todos na pasta /scripts:

▶ install.ps1

Cria ambiente virtual e instala dependências

▶ run_local.ps1

Executa API localmente

▶ run_docker.ps1

Executa API via Docker

Conclusão

O projeto atende a todos os requisitos da atividade:

✔ API implementada
✔ Modelo de recomendação
✔ Dockerfile
✔ docker-compose
✔ Testes unitários e de integração
✔ Documentação completa
✔ Scripts de execução
✔ Estrutura organizada
✔ Executável via VS Code e Docker