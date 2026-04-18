## Execução com Docker

O chatbot é executado em terminal interativo. Foi usado no projeto o modelo da Groq.

### Pré-requisito

Ter o arquivo `.env` na raiz do projeto com a chave da API:

```env
GROQ_API_KEY=chave
```

### Estrutura final do projeto

dot_chatbot/
├── chatbot.py # código do chatbot
├── dependency_info.txt # dependências Python
├── Dockerfile # imagem Docker
├── docker-compose.yml # orquestração do container
└── .env # chave da API válida até 18/05/2026

**Construir a imagem:**

```bash
docker compose build --no-cache
```

**Rodar o chatbot de forma interativa:**

```bash
docker compose run --rm chatbot
```
