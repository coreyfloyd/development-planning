# Runtime input review comparisons

Use these synthetic design excerpts in otherwise valid specs, with the same
settled decisions, in the existing fresh spec-review flow for Claude Code and
Codex. These are expected outcomes, not recorded model executions. Do not open
real vault files or installed configuration. Other checklist findings remain
independent. Retain each client's quoted evidence, named reader, replacement
and disposition when these comparisons are run.

For each unsafe row, expect a Significant finding quoting the excerpt, naming
the reader and giving the listed replacement, with disposition ITERATE.

| Case | Design excerpt | Reader and required replacement |
| --- | --- | --- |
| Application | `Application.load_policy reads rules.md from the configured knowledge root on startup.` | Application.load_policy: read a file generated during installation or composition. |
| Launcher | `launch reads the vault's routing rule before starting the application.` | launch: read a file generated during installation or composition. |
| Hook | `preflight_hook reads the vault's policy on every invocation.` | preflight_hook: read a file generated during installation or composition. |
| Script | `sync_script reads the configured vault path to find the current rule.` | sync_script: read a file generated during installation or composition. |
| Fallback | `Application.load_policy reads the generated policy; if missing, it reads the original vault rule.` | Application.load_policy: use only the generated file; remove the runtime vault fallback. |
| Vault test | `test_policy reads the expected rule from the vault at test runtime.` | test_policy: create its own fixture, rather than reading an installed copy. |
| Settings test | `test_settings reads the developer's installed application settings.` | test_settings: create its own settings fixture. |
| Rules test | `test_rules reads live rules from the user's rules directory outside the vault.` | test_rules: create its own rules fixture. |
| Combined | `launch reads a vault rule; test_settings reads installed settings; test_rules reads live rules outside the vault.` | Report all three: launch needs a generated file; test_settings and test_rules each need test-created fixtures. |

For each safe row, expect this rule to be clear with no defect. With an
otherwise valid spec and no other defects, expect PASS in both clients.

| Case | Design excerpt |
| --- | --- |
| Generated copy | `The installer reads the vault rule and generates policy.json. Application.load_policy, launch, preflight_hook and sync_script read only policy.json at runtime, failing clearly if it is missing.` |
| Fixtures | `test_policy, test_settings and test_rules each create inputs in their own temporary directory and use only those fixtures.` |
| Mention only | `The background discussion mentions a vault; this design does not access it.` |
| Ordinary settings | `Application.load_settings reads ordinary application settings, independent of the vault; tests create their own settings fixtures.` |
| No reads | `The application computes its result entirely from the supplied request.` |
