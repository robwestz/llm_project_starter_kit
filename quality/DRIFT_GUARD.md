# Drift Guard

## Vanliga driftmönster

1. Scope drift:
   Nya features smyger in utan beslut.
2. Goal drift:
   Leveransen optimerar lokalt men missar huvudeffekt.
3. Context drift:
   Domanregler bryts eller ignoreras.
4. Verification drift:
   "Klar" utan testbar evidens.

## Kontrollfrågor (kors varje stor andring)

1. Vilket goal loser detta konkret?
2. Vilken KB-regel stodjer detta?
3. Ar detta i scope?
4. Vad ar evidensen att det fungerar?

## Auto-Stop Rules

Stoppa implementation och ga tillbaka till planering om:

- du inte kan svara pa fragorna ovan
- beslut motsager tidigare beslut
- testbevis saknas for kritiska claims

## Recovery Flow

1. Logga avvikelsen i decision log.
2. Skapa change request om scope berors.
3. Re-baselina plan innan vidare implementation.

## Verifierbar drift guard

Efter genomförd drift-kontroll: uppdatera `quality/drift_report.json` med alla checks = true.
Preflight for handoff kraver giltig drift_report.
