# Build from the repository root. Only copy the public index, not the repository.
FROM python:3.12-slim
WORKDIR /app
COPY integrations/mcp/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY integrations/mcp/catalogue.py integrations/mcp/server.py ./
COPY vigil/VIGIL.Incidents.Index.json /data/index.json
RUN useradd --system --uid 10001 vigil
USER 10001
ENV VIGIL_INDEX=/data/index.json HOST=0.0.0.0 PORT=8000 PYTHONDONTWRITEBYTECODE=1
EXPOSE 8000
CMD ["python", "server.py"]
