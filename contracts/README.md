# Contracts

Syfte: gora projektets kritiska artefakter maskinlasbara sa att gates kan valideras.

## Struktur

- `schemas/`: JSON-schema for contracts
- `instances/`: faktiska contract-filer for projektet

## Stage-based minimum contracts

Context stage:

1. `instances/goals.contract.json` finns och validerar.

Plan stage:

1. `instances/goals.contract.json` finns och validerar.
2. `instances/plan.contract.json` finns och validerar.
3. `instances/coverage.contract.json` finns och validerar.

Handoff stage:

1. Alla ovan.
2. `instances/handoff.contract.json` finns och validerar.

## Arbetsprincip

- Markdown-filer ar primara arbetsdokument.
- Contract-filer ar den strukturerade sammanfattningen som gates kontrollerar.
- Om markdown och contract motsager varandra: folj `context/CONTEXT_MANIFEST.md` och logga beslut.
