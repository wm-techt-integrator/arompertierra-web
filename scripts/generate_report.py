import json
from datetime import datetime, timezone
from pathlib import Path

def main():
    assumptions = json.loads(Path("data/assumptions/projections_2026_2036.json").read_text(encoding="utf-8"))
    climate = json.loads(Path("data/clean/climate_summary_panama.json").read_text(encoding="utf-8"))

    lines = [
        "# Reporte Semanal — A Romper Tierra (`#AromperTierra`)",
        f"**Generado (UTC):** {datetime.now(timezone.utc).isoformat()}",
        f"**Fuente climática:** {climate.get('source', 'NASA POWER')}",
        "",
        "![Proyección y Lluvia](projection_and_rain.png)",
        "",
        "## Zonas Piloto de Panamá",
    ]
    for z in climate.get("zones", []):
        val = f"{z['rain_mm_2025']} mm (2025)" if "rain_mm_2025" in z else f"{z.get('annual_rain_mm_ref', 'N/D')} mm ref"
        lines.append(f"- **{z['name']}** ({z.get('status', 'seed')}): {val}")

    lines.extend([
        "",
        "## Semáforo de Proyección (2026–2036)",
        f"- Meta Panamá (`#AromperTierra`): {assumptions['panama_arompertierra_k_ha'][0]}K → {assumptions['panama_arompertierra_k_ha'][-1]}K ha",
        f"- EE. UU. cultivo activo: {assumptions['usa_cropland_m_ha'][0]}M → {assumptions['usa_cropland_m_ha'][-1]}M ha",
    ])
    Path("reports/weekly_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("OK: reports/weekly_report.md generado.")

if __name__ == "__main__":
    main()
