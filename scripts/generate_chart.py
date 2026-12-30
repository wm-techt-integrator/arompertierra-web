import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    assump = json.loads(Path("data/assumptions/projections_2026_2036.json").read_text(encoding="utf-8"))
    clim = json.loads(Path("data/clean/climate_summary_panama.json").read_text(encoding="utf-8"))
    Path("reports").mkdir(exist_ok=True)

    plt.style.use("dark_background")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), facecolor="#0B0D10")
    for ax in (ax1, ax2):
        ax.set_facecolor("#13171D")

    years = assump["years"]
    ax1.plot(years, assump["panama_arompertierra_k_ha"], marker="o", color="#10B981", linewidth=2.5, label="#AromperTierra")
    ax1.plot(years, assump["panama_inertial_k_ha"], marker="s", linestyle="--", color="#94A3B8", linewidth=1.8, label="Inercial")
    ax1.set_title("Panamá: Hectáreas (miles)", color="#F8FAFC", fontsize=11)
    ax1.set_xlabel("Año")
    ax1.set_ylabel("Miles de ha")
    ax1.grid(alpha=0.2)
    ax1.legend(frameon=False)

    zones = [z["name"] for z in clim.get("zones", [])]
    vals = [z.get("rain_mm_2025", z.get("annual_rain_mm_ref", 0)) for z in clim.get("zones", [])]
    ax2.bar(zones, vals, color="#0EA5E9", width=0.55)
    ax2.set_title("Lluvia Zonas Piloto (mm)", color="#F8FAFC", fontsize=11)
    ax2.set_ylabel("mm")
    ax2.tick_params(axis="x", rotation=15)
    ax2.grid(axis="y", alpha=0.2)

    plt.tight_layout()
    plt.savefig("reports/projection_and_rain.png", dpi=150, facecolor="#0B0D10")
    plt.close(fig)
    print("OK: reports/projection_and_rain.png generado.")

if __name__ == "__main__":
    main()
