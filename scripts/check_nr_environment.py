"""Check whether local Einstein Toolkit or GRChombo commands are available."""

from __future__ import annotations

import shutil


COMMANDS = ["GetComponents", "simfactory", "sim", "grchombo", "mpirun", "mpiexec"]


def main() -> None:
    found = {}
    for command in COMMANDS:
        found[command] = shutil.which(command)
    for command, path in found.items():
        status = path if path else "not found"
        print(f"{command}: {status}")
    if not any(found[name] for name in ["GetComponents", "simfactory", "sim", "grchombo"]):
        print("NR framework commands were not found. Install/build ET or GRChombo before real runs.")


if __name__ == "__main__":
    main()

