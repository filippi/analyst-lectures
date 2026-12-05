"""Rejeu des cinq fenêtres WRF-LES publiées par Juliano et al. (2024).

Figure 1, CC BY 4.0, https://doi.org/10.5194/nhess-24-47-2024 .
L'image originale est conservée dans assets/lahaina. Chaque image du film
montre une paire de panneaux et leur légende commune, sans interpolation.
"""
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
# Bornes verticales repérées sur la figure (référence de 814 px de haut).
WINDOWS = [
    (
        0,
        136,
        "05 h 00 – 05 h 45",
        "Le ressaut se situe sur le versant, en amont du foyer.",
    ),
    (142, 279, "09 h 00 – 09 h 45", "Le ressaut simulé se rapproche du site du foyer."),
    (
        284,
        419,
        "15 h 30 – 16 h 15",
        "Le flux d’est traverse la ville et le ressaut passe au large.",
    ),
    (425, 561, "18 h 45 – 19 h 30", "La limite se rapproche de la côte."),
    (568, 699, "22 h 00 – 22 h 45", "Le ressaut revient sur les terres."),
]


def render():
    out = ROOT / "assets/figures"
    out.mkdir(exist_ok=True, parents=True)
    with Image.open(ROOT / "assets/lahaina/juliano-fig1.png") as original:
        img = original.convert("RGB")

    def band(y0, y1):
        return img.crop(
            (0, round(y0 * img.height / 814), img.width, round(y1 * img.height / 814))
        )

    fig = plt.figure(figsize=(10, 5.2))
    panel = fig.add_axes([0.055, 0.38, 0.90, 0.43])
    legend = fig.add_axes([0.055, 0.138, 0.90, 0.20])
    legend.imshow(band(727, 814))
    legend.axis("off")
    fig.text(
        0.055,
        0.91,
        "Lahaina · 8 août 2023",
        fontsize=21,
        weight="bold",
        color="#263f4c",
    )
    clock = fig.text(0.945, 0.91, "", ha="right", fontsize=14, color="#216e91")
    fig.text(0.055, 0.834, "Coupe ouest–est à travers Lahaina", fontsize=12)
    fig.text(0.79, 0.834, "Vue en plan", fontsize=12)
    note = fig.text(0.055, 0.095, "", fontsize=12, color="#263f4c")
    fig.text(
        0.055,
        0.033,
        "Simulation WRF-LES · Juliano et al. (2024), fig. 1 · CC BY 4.0 · panneaux recadrés",
        fontsize=9,
        color="#47606c",
    )
    writer = FFMpegWriter(
        fps=1,
        codec="libx264",
        extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    with writer.saving(fig, out / "lahaina.mp4", dpi=140):
        for j, (top, bottom, time, description) in enumerate(WINDOWS):
            panel.clear()
            panel.imshow(band(top, bottom))
            panel.axis("off")
            clock.set_text(time + " HST")
            note.set_text(description)
            for _ in range(4):
                writer.grab_frame()
            if j == 2:
                fig.savefig(out / "lahaina.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    render()
