param(
    [ValidateSet('dsh', 'claude', 'codex', 'cursor', 'gemini', 'project')]
    [string]$Agent = 'dsh',

    [ValidateSet('user', 'project')]
    [string]$Scope = 'user',

    [string]$ProjectRoot = (Get-Location).Path
)

$ErrorActionPreference = 'Stop'

$skillName = 'academic-english-toolkit'
$source = (Resolve-Path (Join-Path $PSScriptRoot "..\skills\$skillName")).Path
$homeDir = [Environment]::GetFolderPath('UserProfile')
$roots = @()

if ($Scope -eq 'project') {
    $ProjectRoot = (Resolve-Path $ProjectRoot).Path
    if ($Agent -eq 'dsh') {
        $roots = @((Join-Path $ProjectRoot '.dsh\skills'))
    }
    elseif ($Agent -eq 'claude') {
        $roots = @((Join-Path $ProjectRoot '.claude\skills'))
    }
    elseif ($Agent -eq 'project') {
        $roots = @(
            (Join-Path $ProjectRoot '.agents\skills'),
            (Join-Path $ProjectRoot '.claude\skills')
        )
    }
    else {
        # Portable project-local convention for Codex, Cursor, Gemini CLI, and other Agent Skills clients.
        $roots = @((Join-Path $ProjectRoot '.agents\skills'))
    }
}
else {
    switch ($Agent) {
        'dsh'     { $roots = @((Join-Path $homeDir '.dsh\skills')) }
        'claude'  { $roots = @((Join-Path $homeDir '.claude\skills')) }
        'codex'   { $roots = @((Join-Path $homeDir '.agents\skills')) }
        'cursor'  { $roots = @((Join-Path $homeDir '.cursor\skills')) }
        'gemini'  { $roots = @((Join-Path $homeDir '.gemini\skills')) }
        'project' { throw 'Use -Agent project with -Scope project.' }
    }
}

foreach ($root in $roots) {
    New-Item -ItemType Directory -Force -Path $root | Out-Null
    $destination = Join-Path $root $skillName
    if (Test-Path -LiteralPath $destination) {
        Remove-Item -LiteralPath $destination -Recurse -Force
    }
    Copy-Item -LiteralPath $source -Destination $destination -Recurse -Force
    Write-Host "Installed: $destination"
}

Write-Host ''
Write-Host 'Start a new session (or reload the agent) and check that the skill is listed.'
Write-Host 'Example prompt: Use academic-english-toolkit to review my paragraph and its source use.'
