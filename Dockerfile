FROM python:3.12-slim

WORKDIR /app

COPY dependency_info.txt .
RUN pip install --no-cache-dir -r dependency_info.txt

COPY . .

# -u para que os prints aparecem em tempo real no terminal
CMD ["python", "-u", "chatbot.py"]