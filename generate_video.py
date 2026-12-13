from pathlib import Path

import matplotlib
import imageio_ffmpeg

matplotlib.use("Agg")

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np


OUTPUT = Path(__file__).resolve().parent / "static" / "video" / "clt_simulation.mp4"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

np.random.seed(42)
sample_sizes = [1, 2, 5, 10, 30, 50]
repetitions = 5000
bins = np.linspace(-1.5, 5.5, 70)

fig, ax = plt.subplots(figsize=(8, 4.5), dpi=120)
fig.patch.set_facecolor("#f7faff")
ax.set_facecolor("#ffffff")


def update(frame):
    n = sample_sizes[frame]
    samples = np.random.exponential(scale=1.0, size=(repetitions, n))
    means = samples.mean(axis=1)

    ax.clear()
    ax.hist(means, bins=bins, density=True, color="#0b79d0",
            edgecolor="#083b70", alpha=0.85)

    ax.axvline(1.0, color="#e76f51", linestyle="--", linewidth=2,
               label="Kỳ vọng μ = 1")
    ax.set_xlim(-0.2, 4.2)
    ax.set_ylim(0, 1.8)
    ax.set_title(
        f"Mô phỏng phân phối trung bình mẫu (n = {n})",
        fontsize=16,
        fontweight="bold",
    )
    ax.set_xlabel("Trung bình mẫu")
    ax.set_ylabel("Mật độ")
    ax.grid(axis="y", alpha=0.18)
    ax.legend(loc="upper right")


anim = animation.FuncAnimation(fig, update, frames=len(sample_sizes), interval=1200)
plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
writer = animation.FFMpegWriter(fps=1, bitrate=1800)
anim.save(OUTPUT, writer=writer)
print(OUTPUT)
