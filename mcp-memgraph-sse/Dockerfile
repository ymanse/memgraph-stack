FROM python:3.11-slim

RUN pip install --no-cache-dir mcp-memgraph==0.1.10

COPY entrypoint.py /app/entrypoint.py

EXPOSE 8000

CMD ["python", "/app/entrypoint.py"]
