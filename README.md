# pr-review-agent

Agente revisor de pull requests en Python y TypeScript con la API de Claude: encuentra bugs y riesgos y redacta comentarios que una persona aprueba antes de publicarlos. Es el proyecto práctico de la preparación de las certificaciones Claude Developer Foundations y Developer Professional, y crece por fases.

## Estructura

| Carpeta | Lenguaje | Para qué |
|---|---|---|
| `agent/` | Python | Núcleo del agente: CLI, bucle de herramientas, orquestador |
| `mcp-server/` | TypeScript | MCP server que expone las convenciones del repo (`docs/conventions.md`) |
| `demo-target/` | Python | Código de juguete que se revisa en los PRs de prueba |
| `evals/cases/` | — | Diffs con bugs sembrados y el resultado esperado |

## Roadmap

### Fase 0: esqueleto (hasta el 12/12/2026, en paralelo a CCAO-F)
- [x] Estructura del repo, `.gitignore`, `.env.example`
- [x] Primer caso de eval (SQL injection)
- [ ] Python y TS arrancan en local; API key configurada en `.env`

### Fase 1: Developer Foundations (14/12/2026 al 15/1/2027)
- [ ] 1.1 Diff → hallazgos en JSON con schema; tokens, troceo de diffs, prompt caching
- [ ] 1.2 Tools (`read_file`, `search_repo`, `get_pr`) con bucle agéntico manual
- [ ] 1.3 MCP server de convenciones + Skill `review-checklist` usada desde Claude Code
- [ ] 1.4 Borrador → aprobación humana → publicar; tests de prompt injection; secretos
- [ ] 1.5 ~20 casos de eval, precision/recall, coste y latencia Haiku vs Sonnet

### Fase 2: Developer Professional (18/1 al 12/3/2027)
- [ ] Orquestador + subagentes paralelos (seguridad, tests, estilo) y deduplicación
- [ ] Retrieval sobre docs, ADRs e historial de PRs, con citas
- [ ] Observabilidad: trazas de tokens, coste, latencia y tool calls
- [ ] LLM-as-judge calibrado con etiquetas manuales
- [ ] Guardrails: allowlist de tools, límite de presupuesto, validación de salida
- [ ] Simulacro de incidente + postmortem
- [ ] Flota en GitHub Actions sobre varios PRs, con reintentos y rate limits
- [ ] Routing de modelos y Batch API

## Arranque rápido

```bash
cp .env.example .env   # y pon tu ANTHROPIC_API_KEY
cd agent && python -m venv .venv && . .venv/bin/activate && pip install -e '.[dev]' && pytest
pr-review ../evals/cases/001-sql-injection.diff
cd ../mcp-server && npm install && npm run build && npm start
```
