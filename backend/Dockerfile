# FROM: imagem de partida. Python 3.13 em Linux "slim" (versão enxuta). O Django 6.1 exige Python 3.12 ou mais novo
FROM python:3.13-slim

# ENV: variáveis do container.
# PYTHONDONTWRITEBYTECODE=1: não cria os arquivos .pyc (__pycache__) dentro do container
# PYTHONUNBUFFERED=1: mostra prints e logs na hora, sem atraso
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# WORKDIR: cria a pasta /app dentro do container e entra nela; os próximos comandos rodam lá
WORKDIR /app

# COPY: copia só o requirements.txt primeiro. Assim o Docker guarda o pip install em cache e só refaz quando as bibliotecas mudam
COPY requirements.txt .
# RUN: roda um comando durante a construção da imagem. Instala as bibliotecas; --no-cache-dir deixa a imagem menor
RUN pip install --no-cache-dir -r requirements.txt

# COPY: agora copia o resto do projeto (menos o que está no .dockerignore)
COPY . .

# EXPOSE: documenta que a aplicação usa a porta 8000
EXPOSE 8000

# CMD: comando que roda quando o container liga. 0.0.0.0 aceita conexões de fora do container (com 127.0.0.1 o navegador não alcançaria a API)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
