# Changelog

## 1.0.5
- Netimport og eksport følger fortegnet i P1-effekt; forældet Node-RED-retning er kun diagnostik.
- Viser 0 kWh eksport, når den monotone P1-eksporttæller er uændret før midnat og nu.
- Bevarer ukendt ved ændret tæller uden brugbar midnatsmåling.

## 1.0.4
- Viser manglende fasestrøm og spænding som ukendt i livevisning, historik, eksport og rapport.
- Sætter sikringsalarmer og amperebaseret fasebalance på pause, når målinger mangler.
- Bevarer målt faseeffekt fra P1 og eksisterende pris- og døgnlogik.

## 1.0.3
- Beregner P1-døgnets import og eksport fra tælleren præcis ved lokal midnat.
- Afgrænser døgnets omkostning til energi efter midnat; ingen ændringer af prisparametre.
- Returnerer ukendt dagsenergi fra API ved manglende målehistorik omkring midnat.
- Ingen skriveadgang til P1, EMMA, Huawei eller Optimizer.

## 1.0.2
- Fixes false `LIVE · P1 (DELVIS)` when the Home Assistant direction entity is valid.
- Normalizes hidden Unicode/control characters in the direction state.
- Accepts IMPORT/EXPORT variants without changing the Home Assistant entity.
- Uses the entity's import/export icon as a safe fallback.
- Adds `directionRaw` to `/api/live` for diagnostics.
- No changes to price logic, phases, Optimizer, EMMA or Huawei control.

## 1.0.1
- Home Assistant Apps compatible package
- `homeassistant_config` read-only mapping
- Ingress on port 8791
- Supervisor API token support
- Raspberry Pi 5 / aarch64
