param(
    [string]$Params = "results/grchombo_pbh.params",
    [string]$Executable = ".\GRChombo.exe"
)

if (-not (Test-Path $Executable)) {
    Write-Error "GRChombo executable was not found at $Executable. Build GRChombo first, then rerun."
    exit 1
}

& $Executable $Params

