# Onboarding

Onboarding-generator for LLM Project Starter Kit med tre profiler: minimal, standard, full.

## Snabbstart

```powershell
py -3 onboarding/init_project.py
```

Eller med svarfil (non-interaktiv):

```powershell
py -3 onboarding/init_project.py --answers-file onboarding/sample_answers.json
```

## Filer

- `init_project.py` – Huvudgenerator
- `ONBOARDING_GUIDE.md` – Fullstandig dokumentation
- `sample_answers.json` – Exempel pa svarfil for non-interaktiv korning
- `verify_onboarding.py` – Verifieringstester (dry-run, init, validate_contracts, framework dry-run)

## Verifiering

```powershell
py -3 onboarding/verify_onboarding.py
```
