.PHONY: up down logs rebuild scale

up:
\tdocker compose up -d --build

down:
\tdocker compose down -v

logs:
\tdocker compose logs -f

rebuild:
\tdocker compose build --no-cache

scale:
\tdocker compose up -d --scale api=2