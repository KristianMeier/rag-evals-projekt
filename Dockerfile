FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv

WORKDIR /app
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH=/opt/venv/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    AZURE_CONFIG_DIR=/azure

# Azure CLI i sit eget miljø: "az login" giver appen adgang til Key Vault uden nøgler i filer
RUN UV_TOOL_DIR=/opt/uv-tools UV_TOOL_BIN_DIR=/usr/local/bin uv tool install --no-cache --prerelease allow azure-cli==2.94.1

# Pakkerne først, så de ikke hentes igen, når kun koden ændres
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project --no-dev

COPY . .

# MCP-server og chatbot-backend (siden kører i containeren web)
EXPOSE 7862 7865
CMD ["python", "start_alle.py"]
