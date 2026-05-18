# PBH Numerical-Relativity Bridge

This repo connects the PBH toy portfolio to real numerical-relativity workflows
without pretending that a full NR simulation has already been run.

It provides:

- Einstein Toolkit parameter-file templates.
- GRChombo parameter-file templates.
- environment checks for local installs.
- parsers for horizon/compaction-style CSV outputs.
- comparison plots against clearly labeled fixture data.
- tests that verify the bridge code and generated files.

## Current Status

On this machine, Einstein Toolkit, GRChombo, and MPI executables were not found
in `PATH` during setup. That means this repo is **NR-ready**, not
NR-validated. The included data in `sample_data/` is synthetic fixture data for
testing parser and plotting code.

## Run Local Checks

```bash
python nr_bridge.py --write-configs --make-plots
python scripts/check_nr_environment.py
pytest
```

Generated artifacts:

- `results/einstein_toolkit_pbh.par`
- `results/grchombo_pbh.params`
- `results/synthetic_nr_comparison.csv`
- `results/nr_fixture_comparison.png`
- `results/schwarzschild_lensing_demo.html`

## How This Uses Einstein Toolkit And GRChombo Honestly

Einstein Toolkit and GRChombo are not lightweight Python packages. They require
separate source checkouts, build systems, MPI, compiler stacks, and
problem-specific initial data. This repo therefore does three real things:

1. Generates starting configuration files for both frameworks.
2. Provides run wrappers that fail clearly if the tools are missing.
3. Parses and compares exported simulation data once a real run exists.

It does not label synthetic fixtures as real NR output.

## References

- Einstein Toolkit: https://einsteintoolkit.org/
- Einstein Toolkit tutorials: https://einsteintoolkit.org/documentation/tutorials/
- GRChombo: https://www.grchombo.org/
- GRChombo documentation: https://grchombo.github.io/

