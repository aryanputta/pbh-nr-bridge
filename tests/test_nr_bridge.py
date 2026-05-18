from pathlib import Path

import numpy as np

from nr_bridge import (
    PBHNRConfig,
    make_comparison_plot,
    read_nr_csv,
    write_einstein_toolkit_parfile,
    write_grchombo_params,
    write_lensing_demo,
    write_synthetic_fixture,
)


def test_config_generation(tmp_path):
    config = PBHNRConfig()
    et_path = tmp_path / "pbh.par"
    gr_path = tmp_path / "pbh.params"
    write_einstein_toolkit_parfile(config, et_path)
    write_grchombo_params(config, gr_path)
    assert "Einstein Toolkit PBH" in et_path.read_text(encoding="utf-8")
    assert "GRChombo PBH" in gr_path.read_text(encoding="utf-8")


def test_fixture_parser_and_plot(tmp_path):
    csv_path = tmp_path / "fixture.csv"
    plot_path = tmp_path / "plot.png"
    write_synthetic_fixture(csv_path)
    data = read_nr_csv(csv_path)
    assert {"time", "compactness", "horizon_mass"} == set(data)
    assert np.any(data["compactness"] > 0.42)
    make_comparison_plot(data, plot_path)
    assert plot_path.exists()


def test_lensing_demo_written(tmp_path):
    path = Path(tmp_path) / "demo.html"
    write_lensing_demo(path)
    assert path.exists()
    assert "PBH Schwarzschild Lensing Toy Demo" in path.read_text(encoding="utf-8")

