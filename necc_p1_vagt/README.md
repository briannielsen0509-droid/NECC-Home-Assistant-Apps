# NECC P1 VAGT – RPi5 / Home Assistant app 1.0.3

Beregner P1-døgnets start ud fra HA-historik ved lokal midnat. Prisen er et estimat ud fra aktiv NECC Optimizer-konfiguration; HomeWizard-appens pris kan have et andet tarifgrundlag.

Bemærk: Fasestrøm i visningen er estimeret ud fra faseeffekt og 230 V, da HA-konfigurationen ikke indeholder strøm- og spændingsentiteter. Brug ikke estimeret strøm som sikringsmåling.

Changes from 1.0.0:
- Uses current `homeassistant_config` map syntax.
- Home Assistant configuration is mounted read-only at `/homeassistant`.
- Optimizer price config points to `/homeassistant/necc/optimizer/config/necc_optimizer.json`.
- Dockerfile uses current Home Assistant multi-arch base and required app labels.
- Keeps Supervisor API token flow; no `HA_TOKEN.txt` required on Pi.
- P1 remains read-only; no HA/EMMA/Huawei write path is added.
