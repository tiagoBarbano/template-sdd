# SDD model selection policy
models:

  sdd-orchestrator:
    primary: gpt-6-sol
    fallback: claude-sonnet-5.5

  sdd-analysis:
    primary: gpt-6-sol
    fallback: claude-sonnet-5.5

  sdd-context:
    primary: gpt-6-luna
    fallback: claude-sonnet-5.5

  sdd-impact:
    primary: claude-opus-5.5
    fallback: gpt-6-sol

  sdd-specification:
    primary: gpt-6-sol
    fallback: claude-sonnet-5.5

  sdd-implementation:
    primary: claude-sonnet-5.5
    fallback: gpt-6-sol

  sdd-review:
    primary: claude-opus-5.5
    fallback: gpt-6-sol

  sdd-validation:
    primary: claude-sonnet-5.5
    fallback: gpt-6-sol

  sdd-reverse:
    primary: claude-opus-5.5
    fallback: gpt-6-sol

  sdd-frontend-developer:
    primary: claude-sonnet-5.5
    fallback: gpt-5.6-sol

  sdd-confluence-publisher:
    primary: gpt-6-luna
    fallback: claude-sonnet-5.5

  sdd-jira-workflow:
    primary: gpt-6-luna
    fallback: gpt-6-sol