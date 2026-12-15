"""Catálogo declarativo do kit SDD.

Define quais arquivos o instalador copia para o destino: o núcleo sempre
presente, os adaptadores por assistente e os standards por stack.
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# Núcleo (sempre instalado)
# ---------------------------------------------------------------------------

# Pastas do kit copiadas por inteiro (o filtragem de standards acontece em
# STANDARDS_ALWAYS + STACK_FILES abaixo).
CORE_DIRS = [
    "sdd/core",
    "sdd/agents",
    "sdd/workflows",
    "sdd/templates",
    "sdd/schemas",
    "sdd/scripts",
    "sdd/adapters",
    "sdd/docs",
    "sdd/discovery-manager",
]

# Ar avulso sempre instalado.
CORE_FILES = [
    "AGENTS.md",
]

# Estrutura de docs criada no destino (READMEs do kit + contexto).
DOCS_FILES = [
    "docs/README.md",
    "docs/domains/README.md",
    "docs/input/README.md",
    "docs/input/inbox/README.md",
    "docs/plan/README.md",
    "docs/workspace/README.md",
    "docs/workspace/workspace-context.md",
]

# ---------------------------------------------------------------------------
# Assistentes (adaptadores)
# ---------------------------------------------------------------------------

# Cada assistente mapeia para caminhos/copas do repo do kit. O campo
# "exclude" lista caminhos relativo ao destino que não devem ser copiados.
ASSISTANTS = {
    "copilot": {
        "label": "GitHub Copilot",
        "paths": [".github"],
        "exclude": [".github/workflows"],
    },
    "claude": {
        "label": "Claude Code",
        "paths": ["CLAUDE.md"],
        "exclude": [],
    },
    "opencode": {
        "label": "OpenCode",
        "paths": [".opencode"],
        "exclude": [],
    },
    "codex": {
        "label": "Codex",
        "paths": [".agents"],
        "exclude": [],
    },
    "cline": {
        "label": "Cline / Roo Code",
        "paths": [".clinerules"],
        "exclude": [],
    },
    "continue": {
        "label": "Continue",
        "paths": [".continue"],
        "exclude": [],
    },
}

# ---------------------------------------------------------------------------
# Stacks (filtragem de standards)
# ---------------------------------------------------------------------------

# Standards genéricos, instalados em qualquer stack.
STANDARDS_ALWAYS = [
    "sdd/standards/README.md",
    "sdd/standards/ai/engineering-principles.md",
    "sdd/standards/ai/interaction-protocol.md",
    "sdd/standards/ai/model-matrix.md",
    "sdd/standards/ai/README.md",
    "sdd/standards/architecture/README.md",
    "sdd/standards/architecture/project-structure.md",
    "sdd/standards/documentation/confluence-product-docs.md",
    "sdd/standards/documentation/README.md",
    "sdd/standards/quality/README.md",
    "sdd/standards/quality/code-review.md",
    "sdd/standards/quality/definition-of-done.md",
]

# Arquivos específicos por stack. Stacks não escolhidas ficam de fora.
STACK_FILES = {
    "java": [
        "sdd/standards/backend/java-api-guidelines.md",
        "sdd/standards/backend/java-coding-standards.md",
        "sdd/standards/database/java-nosql-mongodb.md",
        "sdd/standards/database/java-sql-persistence.md",
        "sdd/standards/quality/java-additions.md",
        "sdd/standards/testing/java-test-strategy.md",
    ],
    "python": [
        "sdd/standards/backend/python-api-guidelines.md",
        "sdd/standards/backend/python-coding-standards.md",
        "sdd/standards/database/python-nosql-mongodb.md",
        "sdd/standards/database/python-sql-asyncpg.md",
        "sdd/standards/testing/python-pytest.md",
    ],
    "frontend": [
        "sdd/standards/frontend/nextjs-typescript.md",
        "sdd/standards/testing/playwright-e2e.md",
    ],
    "messaging": [
        "sdd/standards/architecture/messaging-patterns.md",
        "sdd/standards/messaging/python-aiohttp-client.md",
        "sdd/standards/messaging/rabbitmq-patterns.md",
        "sdd/standards/messaging/redis-pubsub.md",
        "sdd/standards/quality/messaging-checklist.md",
        "sdd/standards/testing/messaging-testing.md",
    ],
    "cache": [
        "sdd/standards/cache/hardness-rules.md",
        "sdd/standards/cache/python-redis.md",
    ],
}

# READMEs de categoria: copiados somente se a categoria tiver ao menos um
# arquivo instalado (evita README apontando para pasta vazia).
CATEGORY_READMES = {
    "sdd/standards/backend/README.md": "sdd/standards/backend",
    "sdd/standards/database/README.md": "sdd/standards/database",
    "sdd/standards/frontend/README.md": "sdd/standards/frontend",
    "sdd/standards/messaging/README.md": "sdd/standards/messaging",
    "sdd/standards/cache/README.md": "sdd/standards/cache",
    "sdd/standards/testing/README.md": "sdd/standards/testing",
}


# Rótulos amigáveis para o modo guiado (wizard).
STACK_LABELS = {
    "java": "Java 21+ / Spring Boot (API, SQL, MongoDB, testes)",
    "python": "Python assíncrono (API, asyncpg, MongoDB, pytest)",
    "frontend": "Next.js + TypeScript (com testes Playwright)",
    "messaging": "Mensageria (RabbitMQ, Redis Pub/Sub, outbox/saga)",
    "cache": "Cache (hardness rules, Redis em Python)",
}


def assistant_names() -> list[str]:
    return list(ASSISTANTS.keys())


def stack_names() -> list[str]:
    return list(STACK_FILES.keys())


def validate_selection(assistants: list[str], stacks: list[str]) -> None:
    for name in assistants:
        if name not in ASSISTANTS:
            raise SystemExit(
                f"assistente desconhecido: '{name}' "
                f"(opções: {', '.join(assistant_names())})"
            )
    for name in stacks:
        if name not in STACK_FILES:
            raise SystemExit(
                f"stack desconhecida: '{name}' "
                f"(opções: {', '.join(stack_names())})"
            )