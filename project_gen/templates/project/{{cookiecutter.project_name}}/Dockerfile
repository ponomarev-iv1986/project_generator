FROM python:3.11-slim

COPY . .
RUN pip install --upgrade pip && pip install poetry && poetry install --no-root

CMD ["poetry", "run", "pytest", "./tests", "-v"]
