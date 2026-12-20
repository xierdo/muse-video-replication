# Research & Evolution Skills v1.0.0

Two portable Agent Skills for research and continuous workflow improvement.

| Skill | Purpose |
| --- | --- |
| x-research-to-skill | Verify external knowledge, reject unnecessary paid dependencies, and turn proven methods into reusable skills. |
| skill-evolution | Define acceptance gates, capture failures, propose minimal patches, and run regression checks. |

No additional API keys, paid dependencies, or background processes are required by these instruction-only skills. External retrieval and execution depend on tools actually available to the agent.

## Installation (Codex on Windows PowerShell)
Clone this repository to a new directory, then from its root run:

```powershell
$dest = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null
foreach ($name in @('x-research-to-skill','skill-evolution')) {
  $target = Join-Path $dest $name
  if (Test-Path $target) { Write-Warning "Existing skill preserved: $target"; continue }
  Copy-Item -LiteralPath (Join-Path 'skills' $name) -Destination $target -Recurse
}
```

For a project-only install use the project's .agents/skills directory. Restart the agent session if discovery does not refresh. The installer intentionally skips existing directories; compare versions before replacing.

## Example prompts
- "$x-research-to-skill Inspect this X post and GitHub repo; reject paid-only dependencies and extract a reusable sourcing workflow."
- "$skill-evolution Review the failed UGC asset against acceptance gates and propose a minimal regression-tested patch."

## Verification
Check that directory names match SKILL.md YAML names; read descriptions and evaluation cases; test an actual task in Codex before relying on runtime behavior. These skills do not grant computer-control permissions or mirror access.

Official format: https://developers.openai.com/plugins/concepts/skills
