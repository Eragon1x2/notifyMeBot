FROM python:3.11-slim

ENV TZ=Europe/Bucharest
ENV APP_TIMEZONE=Europe/Bucharest

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY app ./app

CMD ["uv", "run", "python", "-m", "app.main"]
