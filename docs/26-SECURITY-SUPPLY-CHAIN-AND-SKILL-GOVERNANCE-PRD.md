# 26 — Security, Supply Chain and Skill Governance PRD

## 1. Threat model
Protect user files/worlds, repository source, credentials, machine environment, downloaded code, release artifacts and third-party license compliance. Main risks: malicious skills/scripts, typosquatted dependencies, supply-chain compromise, unsafe shell commands, accidental secret disclosure and destructive world updates.

## 2. Dependency policy
Use trusted official registries/docs. Pin versions; prefer lockfiles and checksums; review maintainers and permissions; scan vulnerabilities and licenses; document update policy. No unpinned `latest` dependency in release. Do not add packages solely because an AI-generated suggestion names them.

## 3. Claude skills policy
Project-local skill files are guidance, not trusted executable code. Inspect every referenced script and command. Skills may not exfiltrate files, print environment variables, request secrets, disable security controls or perform destructive actions. External skills require review and approval. Keep a skills inventory with name, source, commit/hash, license, permissions and approved status.

## 4. Secrets and privacy
Never commit API tokens, account credentials, private paths, device identifiers beyond test metadata or customer data. Use environment-local secrets where needed. Redact logs and screenshots. No file upload to external research services without permission.

## 5. World data safety
Treat world saves as user data. Always copy before migration or regeneration. No bulk reset or cleanup. Use path allowlists for scripts and dry-run mode for file operations. Log every modified world region.

## 6. Acceptance criteria
- Dependency and skill inventories current.
- No secrets found by secret scan.
- Every external executable/script is reviewed before execution.
- Destructive operations require backup plus explicit approval.
- Build reproducibility and checksum verification pass.
