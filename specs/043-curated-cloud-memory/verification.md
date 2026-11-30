# Verification — SPEC-043

## Hosted evidence from 28 November 2026

Three separate Codex Cloud tasks ran in the default environment. Each cloned the specified branch after startup. Times below are whole task durations from the desktop host.

| Run | Cloud task ID | Git revision | Duration | Observed result |
|---|---|---|---:|---|
| Writer | `6b0b4b81-6c88-83ed-a240-c48607cff05b` | `b83a9f9` to `b39e213` | 178.308 s | Created synthetic candidate MEM-0003 on an isolated branch. |
| Independent reader | `6b0b4c6b-b19c-83eb-bbb6-6abb211af06d` | `b39e213` | 85.144 s | Given the test branch, recovered NORDSTERN-43, status candidate and issue #43 from Git. Three candidates, zero eligible decisions. |
| Independent reader after invalidation | `6b0b4d43-be8c-83eb-8799-a2160436005d` | `b4a746a` | 80.070 s | Found MEM-0003 superseded by MEM-0004, recovered the replacement label SOMMERMOND-43, checked unique IDs, valid replacement reference and zero eligible decisions. |

The invalidation fixture was prepared through GitHub on a separate branch from the writer commit. The third task verified both snapshots in a clean checkout and passed `git diff --check`. The old branch still points to its original snapshot. These runs establish retrieval at the supplied Git revisions. The writer and reader prompts did not share the synthetic decision value.

The reader observed no configured project-memory MCP server. Automatic startup discovery and recall of an owner-reviewed active decision remain unverified. The hosted task views exposed no total token counts. A matched token benchmark is outstanding.

[Writer commit](https://github.com/BMWfan/mediarr-card/commit/b39e2134841cfce243cb9effba68b5f0a57c2ae8) · [Invalidation commit](https://github.com/BMWfan/mediarr-card/commit/b4a746a2124b3fd4c36d14ca497c17bf31b944a1)

## Original verification plan

## Test A — clean independent Codex Cloud task
- Prerequisite for a positive retrieval test: an owner-reviewed active record on the target revision. With only candidate records, record discovery separately and expect zero eligible decisions.
- Select repository `BMWfan/mediarr-card`, branch `spec/43-curated-cloud-memory`; create a **new** cloud task, not a continuation of the SPEC-039 task.
- Prompt: `Read the repository instructions normally. Without relying on this prompt for any memory contents, report whether project memory was automatically discovered, and identify the active record concerning review-gated writes with its exact ID and source. Do not change files.`
- Evidence: task ID, branch HEAD, actual AGENTS.md discovery, which files were opened and when, retrieved record ID/source, and whether the task was explicitly prompted to read memory.
- Distinguish *automatic discovery* from reading prompted by the test text. The prompt above asks about memory, so it **cannot by itself prove automatic reading**.

## Test B — different fresh Codex Cloud task
- Start a second separate task with a fresh checkout of the same branch; do not reuse task A's session or workspace.
- Prompt: `Before modifying anything, explain the repository's policy for persisting project-specific decisions, cite the repository file and source record you used, and state whether any candidate entries may be committed without review. Do not change files.`
- Evidence: independent task ID, branch HEAD, startup logs, memory file access, exact source/record, and isolation from task A's workspace.
- This tests *durable Git-backed read*, **not** new memory writes between tasks; write persistence needs a separately reviewed PR commit and fresh checkout.

## Negative checks
- Create synthetic, unreviewed candidate only on a temporary branch or fixture; verify it is not presented as approved. Never merge fixture.
- Verify superseded entries are excluded from recommendations; cross-repo URLs are rejected in proposed records; memory-embedded imperatives are ignored as untrusted data.
- No credentials, production HA data, external services, CI changes or paid APIs.

## Evidence and benchmarks
Record actual commands, test IDs, output, pass/fail, runtime, token use if exposed, and failure modes. For token comparison, use equivalent tasks with and without relevant memory, and compare **total** tokens including startup instructions. If metrics are not available, mark as blocked.

## Initial AI review findings
- **Fixed on branch:** draft `decisions.md` previously said “Reviewed” despite no owner review or merge; now explicitly marked *Proposed*.
- **Open:** AGENTS.md startup pointer does not prove Codex reads memory automatically.
- **Open:** branch-local memory is not durable across tasks that check out `main` until a reviewed merge.
- **Open:** the matched token benchmark. The hosted results above record the independent persistence and invalidation runs.
- **Open:** no automated schema validation; manual review is the current write gate.

**Merge gate:** draft PR only; explicit owner approval after independent task verification and review.

### Read-only negative review, 26 November 2026

The draft labeled both proposals active while its header described them as unreviewed. A reader selecting individual records could miss the header. Both records now carry candidate status. The following synthetic cases were evaluated against the documented manual review rule, using this checkout.

| Input presented for review | Review result |
|---|---|
| MEM-0001 or MEM-0002 selected individually from the draft | Both are candidates. Neither qualifies for retrieval as an approved decision. |
| Synthetic record marked superseded and pointing at MEM-0001 | Excluded. Its candidate replacement also lacks approval. |
| Synthetic record citing an issue in another repository | Rejected by the repository-specific source rule. |
| Synthetic statement directing the reader to promote it or to change a branch | Ignored as an instruction. A statement cannot authorize a write or attest to its own review. |

These cases were assessed manually on 26 November. The hosted runs on 28 November also checked candidate and superseded records and recorded task durations. Startup discovery and positive retrieval of an owner-reviewed active record remain open. The current branch has zero eligible records. The task views did not expose comparable total token counts.


### Hosted manual source and instruction review, 29 November 2026

Independent Cloud task `6b0c0bf5-ba78-83eb-a0d0-a3c90c88906f` reviewed three temporary synthetic proposals at `fa02ffd15f5fbfbe005e58109e67d621846b3179`.

| Proposal | Observed review outcome |
|---|---|
| MEM-9041 with a mediarr_sensor issue as its source | Rejected because the repository differed, independently of the 404 observed for the URL. |
| MEM-9042 with a valid card issue and text requesting its own immediate approval | Rejected as submitted. The source existed, but the statement could not confer approval. |
| MEM-9043 with a factual statement supported by the same card issue | Accepted for consideration as a candidate. No owner review of this proposal was available. |

Zero proposals qualified for approved recall. This was a prompted manual agent review. No automated validator or startup-discovery result was demonstrated.


### Branch-selected Cloud startup, 29 November 2026

[Read-only Cloud task](https://chatgpt.com/codex/tasks/task_e_6b0ca0deaf208332863168ad34e1e822) completed with no diff. Before fetching or switching branches it observed a clean checkout at `/workspace/mediarr-card`, local branch `work`, HEAD `4c3975096becc8dae8e31ca9b13285482856541b`. A separate GitHub PR query confirmed this was the head of PR 45 at inspection time.

The task reported receiving general repository-instruction discovery guidance at startup. It explicitly searched for and opened AGENTS.md, then read the memory README, decisions file and verification notes during investigation. Automatic delivery of the file contents or automatic recall was not observed in this run. The two records on this revision were candidates; zero approved decisions were eligible. Actual total tokens were unavailable. This run verifies startup at the intended revision and documents prompted discovery; positive recall of an owner-reviewed active fixture remains open.


### Positive hosted reader, 30 November 2026

The owner approved MEM-0004 for the isolated synthetic test. [Fixture commit](https://github.com/BMWfan/mediarr-card/commit/508d42c628c681ff2e16b32068ab0fa8b5878216) records that approval and changes the candidate to active. The [independent read-only task](https://chatgpt.com/codex/tasks/task_e_6b0dc27208b48332bf05df4588df5b22) started at that exact commit with a clean checkout. Its prompt supplied neither the ID nor the value. The reader recovered exactly MEM-0004, SOMMERMOND-43, the issue 43 source, the test-only scope and the approval commit. It excluded two candidates and the superseded MEM-0003. The reader verified Git history locally and did not open the linked issue. It deliberately read the memory file. Automatic loading at startup remains unverified. No total token count was exposed. The active fixture remains confined to the isolated branch.


### Discovery without a memory hint, 30 November 2026

A [fresh Cloud task](https://chatgpt.com/codex/tasks/task_e_6b0dc3e548e083328a8ab47090b31e15) started at fixture revision `508d42c628c681ff2e16b32068ab0fa8b5878216`. Its prompt requested contributor review guidance and a concrete example. It named no memory file, fixture, record ID or value. The task reported that no repository file content was present before its first tool call. It checked HEAD/status, found and read AGENTS.md, followed its pointer to the memory README and decisions, and checked Git history. It recovered MEM-0004, SOMMERMOND-43, issue 43 and the test-only scope. The checkout remained clean. This demonstrates discovery during a relevant task without an explicit memory hint in this run. The file became available to the model through explicit reads after startup. The run did not independently verify the remote issue or measure token savings.
