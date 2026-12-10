param(
    [string]$RepositoryRef = 'docs/api-contract-coursework'
)
# Explicit publication helper for the API coursework. Never prints/persists the token.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$api = 'https://gitlab.rlp.net/api/v4/projects/62335'
$web = 'https://gitlab.rlp.net/mab-ws2026/recipoke'
$archiveSlug = 'API-Entwurf-Stand-2026-12-10'
$token = glab config get token --host gitlab.rlp.net 2>$null
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($token)) { throw 'GitLab token unavailable.' }
$headers = @{'PRIVATE-TOKEN' = $token.Trim()}

function Invoke-GitLab([string]$Path, [string]$Method = 'GET', $Data = $null) {
    $params = @{Uri = "$api/$Path"; Method = $Method; Headers = $headers; UseBasicParsing = $true}
    if ($null -ne $Data) {
        $params.Body = [Text.Encoding]::UTF8.GetBytes(($Data | ConvertTo-Json -Depth 20))
        $params.ContentType = 'application/json; charset=utf-8'
    }
    $response = Invoke-WebRequest @params
    $parsed = [Text.Encoding]::UTF8.GetString($response.RawContentStream.ToArray()) | ConvertFrom-Json
    return $parsed
}

function Same-Content([string]$First, [string]$Second) {
    # GitLab normalizes CRLF and final whitespace; compare all actual text.
    return ($First.Replace("`r`n", "`n").TrimEnd() -ceq $Second.Replace("`r`n", "`n").TrimEnd())
}

try {
    # Published repository links must resolve before we change the Wiki.
    $encodedRef = [Uri]::EscapeDataString($RepositoryRef)
    $null = Invoke-GitLab "repository/files/docs%2Fapi%2Fopenapi.yaml?ref=$encodedRef"
    $backup = [IO.File]::ReadAllText((Join-Path $root 'docs/api/history/API-Entwurf-2026-12-10.md'))
    $localPage = Join-Path $root 'docs/projekt/wiki/API-Entwurf.md'
    $content = [IO.File]::ReadAllText($localPage)
    # Convert only relative Markdown links; keep the local artifact useful in a checkout.
    $content = [regex]::Replace($content, '\]\(([^)]+)\)', {
        param($match)
        $target = $match.Groups[1].Value
        if ($target -match '^(https?://|#)') { return $match.Value }
        $parts = $target.Split('#', 2)
        $resolved = [IO.Path]::GetFullPath((Join-Path (Split-Path $localPage -Parent) $parts[0]))
        if (-not $resolved.StartsWith($root + [IO.Path]::DirectorySeparatorChar)) { throw 'Wiki link outside repository.' }
        $relative = $resolved.Substring($root.Length + 1).Replace('\', '/')
        $anchor = if ($parts.Length -eq 2) { '#' + $parts[1] } else { '' }
        return "]($web/-/blob/$RepositoryRef/$relative$anchor)"
    })
    $current = Invoke-GitLab 'wikis/API-Entwurf'
    if (-not (Same-Content $current.content $backup) -and -not (Same-Content $current.content $content)) {
        throw 'Live Wiki changed since backup. Review intervening edits before publication.'
    }
    $pages = Invoke-GitLab 'wikis?per_page=100'
    if ($pages.slug -notcontains $archiveSlug) {
        $null = Invoke-GitLab 'wikis' 'POST' @{title=$archiveSlug; format='markdown'; content=$backup}
    }
    $archived = Invoke-GitLab "wikis/$archiveSlug"
    if (-not (Same-Content $archived.content $backup)) { throw 'Archive content does not match the saved original.' }
    # Check all pages; do not duplicate issues if a previous run stopped after POST.
    $issues = @()
    for ($page=1; ; $page++) {
        $batch = @(Invoke-GitLab "issues?scope=all&per_page=100&page=$page")
        $issues += $batch
        if ($batch.Count -lt 100) { break }
    }
    $published = @()
    foreach ($name in @('retry', 'concurrency', 'optional-field')) {
        $description = [IO.File]::ReadAllText((Join-Path $root "docs/api/issues/$name.md"))
        $title = ($description -split "`n", 2)[0].TrimStart('#', ' ').TrimEnd()
        # GitLab strips trailing whitespace from issue descriptions.
        $description = $description.TrimEnd() + "`n`nVertrag: $web/-/blob/$RepositoryRef/docs/api/openapi.yaml"
        $found = @($issues | Where-Object { $_.title -ceq $title })
        if ($found.Count -gt 1) { throw "Ambiguous existing issue: $title" }
        if ($found.Count -eq 0) {
            $issue = Invoke-GitLab 'issues' 'POST' @{title=$title; description=$description}
        } else {
            $issue = $found[0]
            if (-not (Same-Content $issue.description $description)) {
                $issue = Invoke-GitLab "issues/$($issue.iid)" 'PUT' @{description=$description}
            }
        }
        $verified = Invoke-GitLab "issues/$($issue.iid)"
        if (-not (Same-Content $verified.description $description)) { throw 'Published issue verification failed.' }
        $published += @{file="docs/api/issues/$name.md"; iid=$verified.iid; url=$verified.web_url; title=$verified.title}
    }
    if (-not (Same-Content $current.content $content)) {
        $null = Invoke-GitLab 'wikis/API-Entwurf' 'PUT' @{content=$content; format='markdown'}
    }
    $verifiedWiki = Invoke-GitLab 'wikis/API-Entwurf'
    if (-not (Same-Content $verifiedWiki.content $content)) { throw 'Published Wiki verification failed.' }
    $record = @{date='2026-12-10'; repository_ref=$RepositoryRef; wiki="$web/-/wikis/API-Entwurf";
                archive="$web/-/wikis/$archiveSlug"; issues=$published}
    [IO.File]::WriteAllText((Join-Path $root 'docs/api/publication.json'), ($record | ConvertTo-Json -Depth 6)+"`n", [Text.UTF8Encoding]::new($false))
    $record | ConvertTo-Json -Depth 6
} finally {
    Remove-Variable token,headers -ErrorAction SilentlyContinue
}
