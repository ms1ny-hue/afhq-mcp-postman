# Contributing

Contributions that improve the existing example, its accuracy, and its reproducibility are welcome. For a proposed change, open an issue or pull request with the intended behavior, the current behavior, a minimal reproducer, and a small, focused diff.

## Local checks

Prerequisites: Python 3 and curl; network access for the read-only public endpoint.

```sh
python3 generate.py
python3 verify.py
```

Run the relevant checks before opening a pull request. Report any checks you could not run and why. For provider or framework changes, identify the tested version and link to the current official documentation.

## Project boundaries

The public six-tool MCP request examples; never add private endpoints, secrets, cookies, or credentials. Keep all example calls read-only and publicly accessible. Do not add unrelated services, paid dependencies, or production deployment scripts to a focused change. Use synthetic fixtures, clearly distinguish browser-only simulations from actual provider SDK behavior, and describe any external prerequisites.

Security-sensitive findings should follow [SECURITY.md](SECURITY.md), rather than a public issue.
