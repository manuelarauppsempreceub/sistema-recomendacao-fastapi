# Imagem base com Python
FROM python:3.11

# Diretório de trabalho dentro do container
WORKDIR /app

# Evitar arquivos .pyc e manter logs "ao vivo"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copia apenas o requirements.txt primeiro (melhora cache do Docker)
COPY requirements.txt .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o restante do código para dentro do container
COPY . .

# Porta exposta pela API
EXPOSE 8000

# Comando padrão para subir a API
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
