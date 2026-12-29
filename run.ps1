uv run --project $PSScriptRoot (Join-Path $PSScriptRoot "scripts\download.py") @args
exit $LASTEXITCODE
