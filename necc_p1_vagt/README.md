# NECC P1 VAGT – RPi5 / Home Assistant app 1.0.5

Beregner P1-døgnets start ud fra HA-historik ved lokal midnat. Prisen er et estimat ud fra aktiv NECC Optimizer-konfiguration; HomeWizard-appens pris kan have et andet tarifgrundlag.

Netretning følger nu fortegnet i den autoritative P1-effekt; gamle Node-RED-retningstal kan ikke vende den. Uændret eksporttæller vises som 0 kWh for dagen. Faseeffekt kommer fra P1 i Home Assistant. Aktuel HA-konfiguration har ingen entiteter for målt fasestrøm eller fasespænding; disse vises derfor som ukendte, og sikringsvurdering er sat på pause. Tilføj først måleentiteter, når de er verificeret mod P1.

Changes from 1.0.0:
- Uses current `homeassistant_config` map syntax.
- Home Assistant configuration is mounted read-only at `/homeassistant`.
- Optimizer price config points to `/homeassistant/necc/optimizer/config/necc_optimizer.json`.
- Dockerfile uses current Home Assistant multi-arch base and required app labels.
- Keeps Supervisor API token flow; no `HA_TOKEN.txt` required on Pi.
- P1 remains read-only; no HA/EMMA/Huawei write path is added.
