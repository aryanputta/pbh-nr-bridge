"""Bridge utilities for PBH toy models and numerical-relativity workflows.

The generated Einstein Toolkit and GRChombo files are starting templates. They
are intentionally conservative and must be reviewed before production runs.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


@dataclass(frozen=True)
class PBHNRConfig:
    amplitude: float = 0.015
    width: float = 0.5
    central_wavenumber_mpc: float = 2.9e5
    grid_points: int = 96
    domain_radius: float = 80.0
    final_time: float = 40.0
    output_every: int = 16

    def validate(self) -> None:
        if self.amplitude <= 0:
            raise ValueError("amplitude must be positive")
        if self.width <= 0:
            raise ValueError("width must be positive")
        if self.central_wavenumber_mpc <= 0:
            raise ValueError("central_wavenumber_mpc must be positive")
        if self.grid_points < 32:
            raise ValueError("grid_points should be at least 32")
        if self.domain_radius <= 0 or self.final_time <= 0:
            raise ValueError("domain_radius and final_time must be positive")


def write_einstein_toolkit_parfile(config: PBHNRConfig, path: Path) -> None:
    """Write a reviewable Einstein Toolkit-style parameter template."""
    config.validate()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""# Einstein Toolkit PBH collapse starting template.
# Review required before production use.
# Toy spectrum amplitude={config.amplitude}, width={config.width}, k0={config.central_wavenumber_mpc} Mpc^-1

ActiveThorns = "Time Carpet CarpetLib CarpetIOBasic IOUtil MoL ADMBase CoordBase Boundary"
ActiveThorns = "$ActiveThorns ML_BSSN ML_BSSN_Helper"

Cactus::cctk_itlast = 100000
Cactus::terminate = "time"
Cactus::cctk_final_time = {config.final_time}

Carpet::domain_from_coordbase = "yes"
CoordBase::xmin = -{config.domain_radius}
CoordBase::xmax =  {config.domain_radius}
CoordBase::ymin = -{config.domain_radius}
CoordBase::ymax =  {config.domain_radius}
CoordBase::zmin = -{config.domain_radius}
CoordBase::zmax =  {config.domain_radius}
CoordBase::dx = {2 * config.domain_radius / config.grid_points:.8f}
CoordBase::dy = {2 * config.domain_radius / config.grid_points:.8f}
CoordBase::dz = {2 * config.domain_radius / config.grid_points:.8f}

IOBasic::outInfo_every = {config.output_every}
IOUtil::out_dir = "output-pbh-template"

# TODO: replace this placeholder with a validated PBH initial-data thorn.
# The toy Python model supplies amplitude and width metadata only; it does not
# create a physically complete BSSN initial-data slice.
""",
        encoding="utf-8",
    )


def write_grchombo_params(config: PBHNRConfig, path: Path) -> None:
    """Write a reviewable GRChombo parameter template."""
    config.validate()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""# GRChombo PBH collapse starting template.
# Review required before production use.
verbosity = 2
max_spatial_derivative_order = 4
num_cells = {config.grid_points} {config.grid_points} {config.grid_points}
domain_length = {2 * config.domain_radius}
max_time = {config.final_time}
checkpoint_interval = {config.output_every}
plot_interval = {config.output_every}

# Toy spectrum metadata for downstream comparison.
pbh_amplitude = {config.amplitude}
pbh_width = {config.width}
pbh_k0_mpc = {config.central_wavenumber_mpc}

# TODO: connect these metadata values to a reviewed scalar-field or curvature
# initial-data implementation in the selected GRChombo application.
""",
        encoding="utf-8",
    )


def read_nr_csv(path: Path) -> dict[str, np.ndarray]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"{path} is empty")
    keys = rows[0].keys()
    return {key: np.asarray([float(row[key]) for row in rows]) for key in keys}


def write_synthetic_fixture(path: Path) -> None:
    """Write synthetic fixture data for parser and plotting tests."""
    path.parent.mkdir(parents=True, exist_ok=True)
    time = np.linspace(0.0, 40.0, 120)
    compactness = 0.12 + 0.36 / (1.0 + np.exp(-(time - 18.0) / 2.8))
    horizon_mass = np.where(compactness > 0.42, 1.0 + 0.018 * (time - time[compactness > 0.42][0]), 0.0)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["time", "compactness", "horizon_mass"])
        for values in zip(time, compactness, horizon_mass):
            writer.writerow([f"{value:.8e}" for value in values])


def make_comparison_plot(data: dict[str, np.ndarray], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 1, figsize=(7.0, 6.2), sharex=True)
    axes[0].plot(data["time"], data["compactness"], color="#2f81f7")
    axes[0].axhline(0.42, color="black", linestyle="--", linewidth=1.0, label="toy collapse threshold")
    axes[0].set_ylabel("Compaction proxy")
    axes[0].set_title("Synthetic NR fixture comparison")
    axes[0].grid(alpha=0.3)
    axes[0].legend()
    axes[1].plot(data["time"], data["horizon_mass"], color="#d97706")
    axes[1].set_xlabel("Simulation time")
    axes[1].set_ylabel("Horizon mass proxy")
    axes[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def write_lensing_demo(path: Path) -> None:
    """Write a local, dependency-free Schwarzschild-style visualization."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>PBH Lensing Demo</title>
<style>body{margin:0;background:#080a0e;color:#edf2f7;font-family:Arial,sans-serif}main{max-width:980px;margin:auto;padding:24px}canvas{width:100%;height:520px;background:#020409;border:1px solid #334155}input{width:100%}</style>
</head><body><main><h1>PBH Schwarzschild Lensing Toy Demo</h1>
<p>Visual toy model for intuition only. Not a numerical-relativity render.</p>
<label>Lens strength <input id="lens" type="range" min="0.2" max="2.5" step="0.05" value="1.1"></label>
<canvas id="c" width="1200" height="650"></canvas></main><script>
const c=document.getElementById('c'),x=c.getContext('2d');
function draw(){const L=+lens.value;x.clearRect(0,0,c.width,c.height);x.fillStyle='#020409';x.fillRect(0,0,c.width,c.height);
for(let i=0;i<700;i++){const y=(i*37)%650,base=(i*91)%1200;let dx=base-600,dy=y-325,r=Math.hypot(dx,dy)+1,bend=130*L/(r+35);x.fillStyle=`hsl(${190+80*Math.sin(i)},70%,${45+20*Math.sin(i*3)}%)`;x.beginPath();x.arc(base+dx/r*bend,y+dy/r*bend,1.5,0,7);x.fill();}
let g=x.createRadialGradient(600,325,70,600,325,270);g.addColorStop(0,'#000');g.addColorStop(.18,'#000');g.addColorStop(.21,'#f59e0b');g.addColorStop(.42,'#7c2d12');g.addColorStop(1,'rgba(0,0,0,0)');
x.fillStyle=g;x.beginPath();x.arc(600,325,270,0,7);x.fill();x.fillStyle='#000';x.beginPath();x.arc(600,325,82,0,7);x.fill();requestAnimationFrame(draw)}draw();
</script></body></html>""",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-configs", action="store_true")
    parser.add_argument("--make-plots", action="store_true")
    args = parser.parse_args()
    results = Path("results")
    config = PBHNRConfig()
    if args.write_configs:
        write_einstein_toolkit_parfile(config, results / "einstein_toolkit_pbh.par")
        write_grchombo_params(config, results / "grchombo_pbh.params")
        write_lensing_demo(results / "schwarzschild_lensing_demo.html")
    fixture = results / "synthetic_nr_comparison.csv"
    write_synthetic_fixture(fixture)
    if args.make_plots:
        make_comparison_plot(read_nr_csv(fixture), results / "nr_fixture_comparison.png")
    print(f"fixture={fixture}")


if __name__ == "__main__":
    main()

