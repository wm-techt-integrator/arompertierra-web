import json, urllib.request
from datetime import datetime, timezone
from pathlib import Path

def fetch_zone(lat, lon, start="20250101", end="20251231"):
    url = (
        f"https://power.larc.nasa.gov/api/temporal/daily/point"
        f"?parameters=PRECTOTCORR,T2M&community=AG&longitude={lon}&latitude={lat}"
        f"&start={start}&end={end}&format=JSON"
    )
    with urllib.request.urlopen(url, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    rain = payload["properties"]["parameter"]["PRECTOTCORR"]
    return round(sum(v for v in rain.values() if v is not None and v >= 0), 1)

def main():
    assumptions = json.loads(Path("data/assumptions/projections_2026_2036.json").read_text(encoding="utf-8"))
    zones_out = []
    for z in assumptions.get("pilot_zones_panama", []):
        try:
            rain_mm = fetch_zone(z["lat"], z["lon"])
            zones_out.append({"name": z["name"], "status": "live", "rain_mm_2025": rain_mm})
        except Exception as exc:
            zones_out.append({"name": z["name"], "status": "fallback", "error": str(exc)})
    out = {
        "source": "NASA POWER API",
        "updated": datetime.now(timezone.utc).isoformat(),
        "zones": zones_out,
    }
    Path("data/clean/climate_summary_panama.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("OK: Resumen climático actualizado.")

if __name__ == "__main__":
    main()
