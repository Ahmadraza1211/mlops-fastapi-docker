FROM python:3.10-slim

WORKDIR /app

# prevent Python from writing bytecode and enable immediate log flushes
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Us e for copy application code and model of docker
COPY . .

# port expose Render default port
EXPOSE 10000

# use for start FastAPI binding dynamically to Render's $PORT (or 10000 locally)
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-10000}"]
