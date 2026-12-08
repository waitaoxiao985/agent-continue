[CmdletBinding()]
param(
  [Parameter(ValueFromRemainingArguments = $true)]
  [string[]]$CliArgs
)

$ErrorActionPreference = 'Stop'

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
  Write-Error 'Node.js (>=18) is required. Install Node.js first: https://nodejs.org/'
  exit 1
}

$localCli = if ($PSScriptRoot) { Join-Path $PSScriptRoot 'bin\cli.mjs' } else { '' }
$cliParams = if ($CliArgs -and $CliArgs.Count -gt 0) { $CliArgs } else { @('install', '--with-hooks') }

if ($localCli -and (Test-Path $localCli)) {
  & node $localCli @cliParams
  exit $LASTEXITCODE
}

$tmpDir = Join-Path ([System.IO.Path]::GetTempPath()) ("agent-continue-" + [Guid]::NewGuid().ToString('N').Substring(0, 8))
New-Item -ItemType Directory -Force -Path $tmpDir | Out-Null

try {
  if (Get-Command git -ErrorAction SilentlyContinue) {
    git clone --depth 1 https://github.com/waitaoxiao985/agent-continue.git $tmpDir | Out-Null
    $entryDir = $tmpDir
  } else {
    $zipPath = Join-Path $tmpDir 'repo.zip'
    Invoke-WebRequest -Uri 'https://github.com/waitaoxiao985/agent-continue/archive/refs/heads/main.zip' -OutFile $zipPath
    Expand-Archive -Path $zipPath -DestinationPath $tmpDir -Force
    $entryDir = Join-Path $tmpDir 'agent-continue-main'
  }
  & node (Join-Path $entryDir 'bin\cli.mjs') @cliParams
  exit $LASTEXITCODE
} finally {
  Remove-Item -Path $tmpDir -Recurse -Force -ErrorAction SilentlyContinue
}
