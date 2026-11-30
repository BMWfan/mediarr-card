# Proposed curated project memory — mediarr-card

This file is a **draft proposal** for SPEC #43, not approved memory until owner review and merge. For this isolated test only, the owner approved MEM-0004 as active on 2026-11-30. This exception is limited to the synthetic reader test. Entries below describe repository workflow only and must be checked against their linked sources before use.

## MEM-0001
- id: MEM-0001
- kind: decision
- status: candidate
- date: 2026-11-15
- source: https://github.com/BMWfan/mediarr-card/issues/43
- statement: The initial cross-task memory MVP uses repository-tracked curated records, automatically read when supported, while additions and invalidations require human review before Git persistence. This does not establish automatic startup loading or cross-session test success.

## MEM-0002
- id: MEM-0002
- kind: finding
- status: candidate
- date: 2026-11-15
- source: https://github.com/BMWfan/mediarr-card/issues/39
- statement: The initial memory MCP proof of concept is scoped to this repository; local client and same-workspace restart checks do not demonstrate persistence across independent hosted Codex tasks.

## MEM-0003
- id: MEM-0003
- kind: decision
- status: superseded
- date: 2026-11-28
- source: https://github.com/BMWfan/mediarr-card/issues/43
- statement: The synthetic SPEC-043 Cloud writer fixture uses the label NORDSTERN-43 for its example decision. This is test data only.
- superseded_by: MEM-0004

## MEM-0004
- id: MEM-0004
- kind: decision
- status: active
- date: 2026-11-28
- source: https://github.com/BMWfan/mediarr-card/issues/43
- statement: The synthetic SPEC-043 invalidation fixture uses the replacement label SOMMERMOND-43. This is test data only.
