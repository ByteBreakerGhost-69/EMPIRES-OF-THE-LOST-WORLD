# 25 — Build Pipeline and Release PRD

## 1. Reproducible build
Pin runtimes, loaders, APIs, dependencies and build plugins in version-controlled build files. Record checksums for generated assets and packages. Use clean checkout build. Release must be reproducible from tag and source revision.

## 2. Pipeline stages
Lint → schema validation → geometry validation → localization scan → asset/license scan → compile/package → install smoke test → functional test → performance test → backup/restore test → release manifest → checksum → archive. Any critical failure stops pipeline.

## 3. Package layout
Separate Java and Bedrock release directories. Never mix a Java JAR into Bedrock pack. Do not include dev-only scripts, credentials, local save files, private research notes or unlicensed source assets. Keep user-facing guide, compatibility matrix, changelog, known issues and checksums.

## 4. Versioning
Project semantic version: major.minor.patch; content schema version separate; world-save schema separate; platform build version separate. Increase major on incompatible save/schema change. Pack manifests use platform-required version fields. Maintain `release/BUILD-MATRIX.md` and `release/RELEASE-MANIFEST.json`.

## 5. Release validation
Install on fresh Java profile and clean Bedrock device profile. Check pack activation, world open, missing dependencies, scripts, entity definitions, resource references, language files and save continuity. Verify archives with CRC and checksums.

## 6. Acceptance criteria
- Build from clean checkout succeeds.
- Artifact manifests list exact game version, loader/API, dependencies and SHA-256.
- Java and Bedrock packages are independent and correctly labelled.
- Release includes changelog, install guide, known issues and test report.
- No build contains credentials, private world saves or files without redistribution rights.
