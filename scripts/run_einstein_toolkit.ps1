param(
    [string]$Parfile = "results/einstein_toolkit_pbh.par",
    [string]$Simulation = "pbh-template"
)

$sim = Get-Command simfactory -ErrorAction SilentlyContinue
if (-not $sim) {
    Write-Error "simfactory was not found. Install Einstein Toolkit and make simfactory available in PATH."
    exit 1
}

simfactory create-run $Simulation --parfile $Parfile

