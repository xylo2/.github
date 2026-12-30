# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A

$script:WorkspaceRoot = Split-Path -Parent $PSScriptRoot

Remove-Item Alias:export -Force -ErrorAction SilentlyContinue
Remove-Item Alias:test -Force -ErrorAction SilentlyContinue

function Resolve-WorkspaceDir {
    param([string]$TargetDir)
    $gitPath = Join-Path $script:WorkspaceRoot $TargetDir
    if (-not (Test-Path -Path $TargetDir -PathType Container) -and
        (Test-Path -Path $gitPath -PathType Container)) {
        return $gitPath
    }
    return $TargetDir
}

function Show-ExportUsage {
    Write-Host "Usage : export <TargetDir|-All> [options]"
    Write-Host "  TargetDir                 Dossier cible (. pour courant)"
    Write-Host "  -All, -a                  Exporte tous les sous-repertoires directs"
    Write-Host "  -Diff                     Exporte statut Git, diff et ajouts"
    Write-Host "  -Commits                  Exporte l'historique des commits"
    Write-Host "  -CommitDetail, -cd <type> Detail commits : files, methods, full"
    Write-Host "  -n, -Limit <N>            Limite le nombre de commits (avec -Commits)"
    Write-Host "  -Commit <hash>            Exporte commits et diff <hash>..HEAD"
    Write-Host "  -o, --output <path>       Chemin du fichier de sortie"
    Write-Host "  -c, --config <path>       Chemin du fichier config.ini"
    Write-Host "  -m, --mode <mode>         Mode : full, code, tests, skeleton"
    Write-Host "  -s, --subpaths <dirs>     Sous-dossiers/fichiers relatifs a inclure"
    Write-Host "  --from-log <path>         Fichiers listes dans ce log"
    Write-Host "  -i, --include <ext>       Extensions a inclure (ex: py,md)"
    Write-Host "  -e, --exclude <glob>      Motifs glob a exclure (ex: *.bak)"
    Write-Host "  --no-gitignore            Ignore les fichiers .gitignore"
    Write-Host "  --include-shared          Inclut les .md de shared_docs_dir"
    Write-Host "  -v, --verbose             Active les logs detailles"
    Write-Host "  -h, /h, --help, -?        Affiche cette aide"
}

function Format-DetailedCommits {
    param([int]$MaxCommits = 0, [bool]$IncludeFullDiff = $false)
    $nl = [Environment]::NewLine
    $gitArgs = @("-c", "safe.directory=*", "-c", "core.quotePath=false",
        "log", "--date=iso-strict")
    if ($MaxCommits -gt 0) { $gitArgs += "-n", "$MaxCommits" }
    if ($IncludeFullDiff) {
        $fmt = "=== COMMIT %h (%H) | %ad ===%nMessage : %s%nDiff :"
        $gitArgs += "-p", "-U2", "--pretty=format:$fmt"
        return ((& git @gitArgs) -join $nl).Trim()
    }
    $fmt = "@@@COMMIT@@@ %h (%H) | %ad%nMessage : %s"
    $gitArgs += "-p", "-U0", "--pretty=format:$fmt"
    $lines = & git @gitArgs
    $out = New-Object System.Collections.Generic.List[string]
    $curFile = ""; $fileStats = @{}; $fileMethods = @{}
    $flushCommit = {
        foreach ($f in $fileStats.Keys) {
            $st = $fileStats[$f]; $mList = @($fileMethods[$f])
            $mSuffix = if ($mList.Count -gt 0) { " | Methodes : " + ($mList -join ", ") } else { "" }
            $out.Add("  $f (+$($st.Get(0))/-$($st.Get(1)))$mSuffix")
        }
        $fileStats.Clear(); $fileMethods.Clear()
    }
    foreach ($line in $lines) {
        if ($line -match '^@@@COMMIT@@@ (?<hdr>.+)$') {
            & $flushCommit; if ($out.Count -gt 0) { $out.Add("") }
            $out.Add("=== COMMIT $($Matches.hdr) ===")
        } elseif ($line -match '^Message : ') {
            $out.Add($line); $out.Add("Fichiers & methodes :")
        } elseif ($line -match '^\+\+\+ b/(?<file>.+)$') {
            $curFile = $Matches.file
            if (-not $fileStats.ContainsKey($curFile)) {
                $fileStats[$curFile] = @(0, 0)
                $fileMethods[$curFile] = New-Object System.Collections.Generic.HashSet[string]
            }
        } elseif ($line -match '^@@ .+ @@ (?<sig>.+)$' -and $curFile) {
            $sig = $Matches.sig.Trim(); if ($sig) { [void]$fileMethods[$curFile].Add($sig) }
        } elseif ($line -match '^\+[^+]' -and $curFile) {
            $fileStats[$curFile].Set(0, $fileStats[$curFile].Get(0) + 1)
        } elseif ($line -match '^-[^-]' -and $curFile) {
            $fileStats[$curFile].Set(1, $fileStats[$curFile].Get(1) + 1)
        }
    }
    & $flushCommit
    return ($out -join $nl).Trim()
}

function Invoke-GitExport {
    param([string]$RepoDir, [string]$SafeName, [string]$OutDir, [string]$CustomOut,
        [string]$Commit, [switch]$CommitsOnly, [string]$Detail = "files", [int]$MaxCommits = 0)
    $nl = [Environment]::NewLine; Push-Location $RepoDir
    try {
        $root = (& git -c safe.directory=* rev-parse --show-toplevel 2>$null)
        if ($LASTEXITCODE -ne 0 -or -not $root) { throw "Aucun depot Git : $RepoDir" }
        $sections = New-Object System.Collections.Generic.List[string]
        if ($CommitsOnly) {
            $snake = ([regex]::Replace($SafeName, '([a-z0-9])([A-Z])', '$1_$2')).ToLower()
            if ($Detail -eq "files") {
                $gitArgs = @("-c", "safe.directory=*", "-c", "core.quotePath=false",
                    "log", "--date=iso-strict", "--name-status")
                if ($MaxCommits -gt 0) { $gitArgs += "-n", "$MaxCommits" }
                $fmt = "=== COMMIT %h (%H) | %ad ===%nMessage : %s%nFichiers :"
                $gitArgs += "--pretty=format:$fmt"
                $rawLog = ((& git @gitArgs) -join $nl).Trim()
            } else { $rawLog = Format-DetailedCommits -MaxCommits $MaxCommits -IncludeFullDiff:($Detail -eq "full") }
            if ($rawLog) { $sections.Add($rawLog) }
            $outFile = if ($CustomOut) { $CustomOut } else { Join-Path $OutDir "${snake}_commits.txt" }
            $emptyMsg = "Aucun commit trouve dans $SafeName.$nl"
        } elseif (-not [string]::IsNullOrWhiteSpace($Commit)) {
            $c = $Commit.Trim()
            $res = (& git -c safe.directory=* rev-parse --verify "${c}^{commit}" 2>$null)
            if ($LASTEXITCODE -ne 0 -or -not $res) { throw "Commit introuvable : $c" }
            $sh = $res.Trim().Substring(0, 8)
            $log = (& git -c safe.directory=* log --oneline "$c..HEAD") -join $nl
            if ($log.Trim()) { $sections.Add("=== COMMITS ($sh..HEAD) ===$nl$($log.Trim())") }
            $stat = (& git -c safe.directory=* diff --stat "$c" HEAD) -join $nl
            if ($stat.Trim()) { $sections.Add("=== DIFF STAT ===$nl$($stat.Trim())") }
            $d = (& git -c safe.directory=* -c core.quotePath=false diff -U2 "$c" HEAD) -join $nl
            if ($d.Trim()) { $sections.Add("=== GIT DIFF ($sh..HEAD) ===$nl$($d.Trim())") }
            $outFile = if ($CustomOut) { $CustomOut } else { Join-Path $OutDir "${SafeName}_commit_diff.txt" }
            $emptyMsg = "Aucune difference entre $sh et HEAD dans $SafeName.$nl"
        } else {
            $st = (& git -c safe.directory=* status --short) -join $nl
            if ($st.Trim()) { $sections.Add("=== GIT STATUS ($SafeName) ===$nl$($st.Trim())") }
            $null = (& git -c safe.directory=* rev-parse --verify HEAD 2>$null)
            $tgt = if ($LASTEXITCODE -eq 0) { "HEAD" } else { "--cached" }
            $td = (& git -c safe.directory=* -c core.quotePath=false diff -U2 $tgt) -join $nl
            if ($td.Trim()) { $sections.Add("=== GIT DIFF ===$nl$($td.Trim())") }
            $untracked = & git -c safe.directory=* -c core.quotePath=false ls-files --others --exclude-standard
            foreach ($rel in $untracked) {
                $cr = $rel.Trim().Trim('"'); if (-not $cr) { continue }
                $ff = Join-Path $RepoDir ($cr -replace "/", "\")
                if (Test-Path -LiteralPath $ff -PathType Leaf) {
                    $body = Get-Content -LiteralPath $ff -Raw -Encoding UTF8
                    $sections.Add("=== NOUVEAU FICHIER : $cr ===$nl$($body.TrimEnd())")
                }
            }
            $outFile = if ($CustomOut) { $CustomOut } else { Join-Path $OutDir "${SafeName}_diff.txt" }
            $emptyMsg = "Aucune modification detectee dans $SafeName.$nl"
        }
        $parentOut = Split-Path -Parent $outFile
        if ($parentOut -and -not (Test-Path -LiteralPath $parentOut)) {
            New-Item -ItemType Directory -Path $parentOut -Force | Out-Null
        }
        $finalText = if ($sections.Count -gt 0) { ($sections -join "$nl$nl") + $nl } else { $emptyMsg }
        [System.IO.File]::WriteAllText($outFile, $finalText, (New-Object System.Text.UTF8Encoding($false)))
        Write-Host "[OK] Export Git : $outFile ($($finalText.Length) car.)" -ForegroundColor Green
    } finally { Pop-Location }
}
function Invoke-SingleExportTarget {
    param([string]$OneTarget, [string]$OutDir, [hashtable]$Opts)
    $raw = $OneTarget.Trim()
    $clean = if ($raw -in @(".", ".\", "./")) { "." } else { $raw.Trim('\', '/') }
    $resolved = if ([System.IO.Path]::IsPathRooted($clean)) { $clean } else { Resolve-WorkspaceDir -TargetDir $clean }
    if (-not [System.IO.Path]::IsPathRooted($resolved)) { $resolved = Join-Path $OutDir $resolved }
    if (-not (Test-Path -LiteralPath $resolved -PathType Container)) { throw "Parametre ou dossier cible invalide : $OneTarget" }
    $repoDir = (Resolve-Path -LiteralPath $resolved).Path.TrimEnd('\', '/')
    $outPrefix = $OutDir.TrimEnd('\', '/') + '\'
    $label = if ($repoDir -ne $OutDir.TrimEnd('\', '/') -and $repoDir.StartsWith($outPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        ($repoDir.Substring($outPrefix.Length) -replace "[\\/]+", "_")
    } else { (Split-Path -Leaf $repoDir).TrimStart('.') }
    $safeName = ($label -replace "[^A-Za-z0-9_.-]", "_")
    $customOut = if (-not [string]::IsNullOrWhiteSpace($Opts.Output)) {
        if ([System.IO.Path]::IsPathRooted($Opts.Output.Trim())) { $Opts.Output.Trim() } else { Join-Path $OutDir $Opts.Output.Trim() }
    } else { "" }
    if ($Opts.Diff -or $Opts.Commits -or -not [string]::IsNullOrWhiteSpace($Opts.Commit)) {
        $gitParams = @{ RepoDir = $repoDir; SafeName = $safeName; OutDir = $OutDir; CustomOut = $customOut; Commit = $Opts.Commit; CommitsOnly = $Opts.Commits; Detail = $Opts.CommitDetail; MaxCommits = $Opts.Limit }
        Invoke-GitExport @gitParams; return 0
    }
    $pyScript = Join-Path $script:WorkspaceRoot "ProjectExporter\export_project.py"
    if (-not (Test-Path -LiteralPath $pyScript)) { throw "Script introuvable : $pyScript" }
    $pyArgs = @()
    if ($customOut) { $pyArgs += @("-o", $customOut) }
    if (-not [string]::IsNullOrWhiteSpace($Opts.Config)) { $pyArgs += @("-c", $Opts.Config) }
    if (-not [string]::IsNullOrWhiteSpace($Opts.Mode)) { $pyArgs += @("--mode", $Opts.Mode) }
    if ($Opts.Subpaths.Count -gt 0) { $pyArgs += "--subpaths"; $pyArgs += $Opts.Subpaths }
    if (-not [string]::IsNullOrWhiteSpace($Opts.FromLog)) { $pyArgs += @("--from-log", $Opts.FromLog) }
    if (-not [string]::IsNullOrWhiteSpace($Opts.Include)) { $pyArgs += @("--include", $Opts.Include) }
    if (-not [string]::IsNullOrWhiteSpace($Opts.Exclude)) { $pyArgs += @("--exclude", $Opts.Exclude) }
    if ($Opts.NoGitignore) { $pyArgs += "--no-gitignore" }
    if ($Opts.IncludeShared) { $pyArgs += "--include-shared" }
    if ($Opts.VerboseLog) { $pyArgs += "--verbose" }
    if ($Opts.ExtraArgs) { $pyArgs += $Opts.ExtraArgs }
    & python "$pyScript" "$repoDir" @pyArgs; return $LASTEXITCODE
}

function export {
    param(
        [Parameter(Position = 0)][string]$TargetDir = "",
        [Alias("a")][switch]$All, [switch]$Diff, [switch]$Commits,
        [Alias("cd")][ValidateSet("files", "methods", "full")][string]$CommitDetail = "files",
        [Alias("n")][int]$Limit = 0, [string]$Commit = "",
        [Alias("o")][string]$Output = "", [Alias("c")][string]$Config = "",
        [Alias("m")][ValidateSet("", "full", "code", "tests", "skeleton")][string]$Mode = "",
        [Alias("s")][string[]]$Subpaths = @(), [string]$FromLog = "",
        [Alias("i")][string]$Include = "", [Alias("e")][string]$Exclude = "",
        [switch]$NoGitignore, [switch]$IncludeShared, [Alias("v")][switch]$VerboseLog,
        [Parameter(ValueFromRemainingArguments = $true)][string[]]$ExtraArgs
    )
    $helpFlags = @("-h", "/h", "--help", "-?", "/?")
    if (($TargetDir -in $helpFlags) -or ($ExtraArgs | Where-Object { $_ -in $helpFlags })) { Show-ExportUsage; return }
    if (-not $All -and [string]::IsNullOrWhiteSpace($TargetDir)) { Write-Host "Dossier cible manquant (ou utiliser -All)." -ForegroundColor Yellow; Show-ExportUsage; return }
    $opts = @{ Diff = [bool]$Diff; Commits = [bool]$Commits; CommitDetail = $CommitDetail; Limit = $Limit; Commit = $Commit; Output = $Output; Config = $Config; Mode = $Mode; Subpaths = $Subpaths; FromLog = $FromLog; Include = $Include; Exclude = $Exclude; NoGitignore = [bool]$NoGitignore; IncludeShared = [bool]$IncludeShared; VerboseLog = [bool]$VerboseLog; ExtraArgs = $ExtraArgs }
    $outDir = (Get-Location).Path
    if ($All) {
        $dirs = Get-ChildItem -LiteralPath $outDir -Directory | Where-Object { $_.Name -notlike ".*" }
        foreach ($d in $dirs) {
            if (($Diff -or $Commits -or $Commit) -and -not (Test-Path -LiteralPath (Join-Path $d.FullName ".git"))) { continue }
            try { $null = Invoke-SingleExportTarget -OneTarget $d.Name -OutDir $outDir -Opts $opts } catch { Write-Warning "Ignore ($($d.Name)) : $($_.Exception.Message)" }
        }
        return
    }
    $code = Invoke-SingleExportTarget -OneTarget $TargetDir -OutDir $outDir -Opts $opts
    if ($code -eq 2) { Write-Host ""; Show-ExportUsage }
}
function diffp {
    param([Parameter(Position = 0)][string]$TargetDir = "", [Alias("o")][string]$Output = "")
    if ([string]::IsNullOrWhiteSpace($TargetDir) -or ($TargetDir -in @("-h", "/h", "--help", "-?", "/?"))) { Show-ExportUsage; return }
    export $TargetDir -Diff -Output $Output
}

function Resolve-TestRunnerInfo {
    param([string]$TargetPath)
    $absTarget = (Resolve-Path -LiteralPath $TargetPath).Path.TrimEnd('\', '/')
    $parentDir = Split-Path -Parent $absTarget
    $candidates = @(
        (Join-Path $absTarget "tools\run_tests_clip.py"),
        (Join-Path $absTarget "run_tests_clip.py")
    )
    if ($parentDir) {
        $candidates += @(
            (Join-Path $parentDir "tools\run_tests_clip.py"),
            (Join-Path $parentDir "run_tests_clip.py")
        )
    }
    $runner = $candidates | Where-Object { Test-Path -Path $_ -PathType Leaf } | Select-Object -First 1
    if (-not $runner) { return $null }
    $runnerDir = Split-Path -Parent $runner
    $projectRoot = if ((Split-Path -Leaf $runnerDir) -ieq "tools") { Split-Path -Parent $runnerDir } else { $runnerDir }
    return @{ Runner = $runner; ProjectRoot = $projectRoot }
}

function test {
    param([Parameter(Position = 0)][string]$TargetDir = ".", [Parameter(ValueFromRemainingArguments = $true)][string[]]$ExtraArgs)
    $resolved = Resolve-WorkspaceDir -TargetDir $TargetDir
    if (-not (Test-Path -Path $resolved -PathType Container)) { Write-Warning "Repertoire invalide : '$resolved'."; return }
    $info = Resolve-TestRunnerInfo -TargetPath $resolved
    if (-not $info) { Write-Warning "Script introuvable pour '$resolved' (ni dans tools\, ni au niveau parent)."; return }
    $pyCandidates = @(
        (Join-Path $resolved ".venv\Scripts\python.exe"),
        (Join-Path $resolved "venv\Scripts\python.exe"),
        (Join-Path $info.ProjectRoot ".venv\Scripts\python.exe"),
        (Join-Path $info.ProjectRoot "venv\Scripts\python.exe")
    )
    $py = ($pyCandidates | Where-Object { Test-Path -Path $_ -PathType Leaf } | Select-Object -First 1)
    if (-not $py) { $py = "python" }
    $hasCiLogs = $ExtraArgs -and ($ExtraArgs -contains "--ci-logs")
    $isStandalone = $hasCiLogs -or ($ExtraArgs -and (($ExtraArgs -contains "--audit-only") -or ($ExtraArgs -contains "--help") -or ($ExtraArgs -contains "-h")))
    [string[]]$cliArgs = if ($isStandalone) { @($info.Runner) } else { @($info.Runner, "--console-log", "--no-clipboard", "--e2e") }
    if ($ExtraArgs) { $cliArgs += $ExtraArgs }
    if ($hasCiLogs) {
        $projName = Split-Path -Leaf $info.ProjectRoot
        $ciLogPath = Join-Path (Get-Location).Path "${projName}_ci_logs.txt"
        & $py @cliArgs 2>&1 | Tee-Object -FilePath $ciLogPath
        return
    }
    & $py @cliArgs
}

$script:DirCompleter = {
    param($cmd, $param, $word, $ast, $bound)
    $clean = $word.Trim('"', "'")
    $endsSep = $clean.EndsWith('\') -or $clean.EndsWith('/')
    $parent = if ($endsSep) { $clean.TrimEnd('\', '/') } elseif ($clean) { Split-Path -Path $clean -Parent } else { "" }
    $leaf = if ($endsSep -or -not $clean) { "" } else { Split-Path -Path $clean -Leaf }
    $search = if ($parent) { $parent } else { "." }
    $local = @(Get-ChildItem -Path $search -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -notlike ".*" -and $_.Name -like "$leaf*" } | ForEach-Object { if ($parent) { Join-Path $parent $_.Name } else { $_.Name } })
    $git = if (-not $parent -and -not $endsSep) { @(Get-ChildItem -Path $script:WorkspaceRoot -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -notlike ".*" -and $_.Name -like "$leaf*" } | ForEach-Object { $_.Name }) } else { @() }
    ($local + $git | Select-Object -Unique) | ForEach-Object { [System.Management.Automation.CompletionResult]::new($_, $_, 'ParameterValue', $_) }
}
Register-ArgumentCompleter -CommandName export, diffp, test -ParameterName TargetDir -ScriptBlock $script:DirCompleter

Register-ArgumentCompleter -CommandName export -ParameterName Subpaths -ScriptBlock {
    param($cmd, $param, $word, $ast, $bound)
    $raw = if ($bound.ContainsKey('TargetDir')) { $bound['TargetDir'] } else { "." }
    $target = Resolve-WorkspaceDir -TargetDir $raw.Trim('"', "'")
    if (-not (Test-Path -Path $target -PathType Container)) { return }
    $clean = $word.Trim('"', "'")
    $endsSep = $clean.EndsWith('\') -or $clean.EndsWith('/')
    $sub = if ($endsSep) { $clean.TrimEnd('\', '/') } elseif ($clean) { Split-Path -Path $clean -Parent } else { "" }
    $leaf = if ($endsSep -or -not $clean) { "" } else { Split-Path -Path $clean -Leaf }
    $search = if ($sub) { Join-Path $target $sub } else { $target }
    $ignored = @("__pycache__", "node_modules", "venv", ".venv")
    Get-ChildItem -Path $search -ErrorAction SilentlyContinue | Where-Object { $_.Name -notlike ".*" -and $_.Name -notin $ignored -and $_.Name -like "$leaf*" } | ForEach-Object {
        $rel = if ($sub) { Join-Path $sub $_.Name } else { $_.Name }
        $val = if ($_.PSIsContainer) { "$rel\" } else { $rel }
        [System.Management.Automation.CompletionResult]::new($val, $val, 'ParameterValue', $val)
    }
}

Set-Alias -Name watch -Value (Join-Path $script:WorkspaceRoot "shared\watch.ps1")
