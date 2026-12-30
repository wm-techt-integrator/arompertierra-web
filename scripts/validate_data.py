import json
from pathlib import Path

def main():
    required = [
        Path("data/assumptions/projections_2026_2036.json"),
        Path("data/clean/baseline_2026.csv"),
        Path("data/clean/climate_summary_panama.json"),
        Path("reports/weekly_report.md"),
        Path("reports/projection_and_rain.png"),
        Path("web/index.html"),
        Path("social/linkedin_launch_post.md"),
        Path("docs/press_release_panama.md"),
    ]
    for p in required:
        assert p.exists(), f"Falta archivo requerido: {p}"

    data = json.loads(required[0].read_text(encoding="utf-8"))
    assert len(data["years"]) == len(data["usa_cropland_m_ha"]) == len(data["panama_arompertierra_k_ha"])

    html = Path("web/index.html").read_text(encoding="utf-8")
    assert "../data/clean/climate_summary_panama.json" in html, "Ruta JSON relativa faltante en web/index.html"
    print("OK: Validación #AromperTierra v11 completa.")

if __name__ == "__main__":
    main()
