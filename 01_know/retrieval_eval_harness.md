# Hybrid Retrieval & Context Budgeting Eval Harness (Pillar K — Know)

**Control Reference:** `KARC-K-03`  
**Owner Role:** AI Systems Architect  
**Context Ceiling:** Strictly `< 4,000` tokens per retrieval assembly (`max_context_tokens <= 4000` in `truth_spec.schema.json`)

---

## 1. Retrieval Architecture

KlarifiARC agents MUST use **hybrid retrieval** combining lexical precision (BM25) and dense vector recall, tuned via an explicit `semanticRatio` parameter:

| Query Class | Recommended `semanticRatio` | Rationale |
| :--- | :---: | :--- |
| Statutory / Control ID lookup (e.g., `KARC-A-02`, `PHIPA s.12`) | `0.25 – 0.35` | Prioritizes exact lexical matches on section numbers and control IDs. |
| Policy & architectural synthesis | `0.60 – 0.70` | Balances conceptual similarity with canonical terminology. |
| Default baseline (`truth_spec.example.json`) | `0.65` | Balanced hybrid default across mixed governance corpora. |

---

## 2. Deterministic Context Budgeting (`< 4,000` Tokens)

To minimize context rot, hallucination, and Context Drift Rate (`CDR <= 0.25`), every retrieval call enforces a hard token budget:

1. **System & Policy Header:** `<= 600` tokens (immutable routing + hard-stop constraints).
2. **Retrieved Ground-Truth Chunks:** `<= 2,800` tokens (top-$k$ reranked chunks with `source_id`, `canonical_uri`, and SHA-256 content hash).
3. **Working State Summary (`state.json`):** `<= 600` tokens.
4. **Hard Cap:** Total injected retrieval context MUST NEVER exceed `4,000` tokens. Overflow chunks are dropped deterministically by reciprocal rank fusion (RRF) score after deduplication.

---

## 3. Automated Evaluation Gates

Before any retrieval pipeline change promotes to `main`, it must pass the golden evaluation dataset:

| Metric | Pass Threshold | Failure Action |
| :--- | :---: | :--- |
| **Recall@5 (Golden Governance Queries)** | `>= 0.92` | Block release; tune chunking or `semanticRatio`. |
| **Citation Grounding Score** | `>= 0.90` | Block release; reject ungrounded synthesis. |
| **Context Token Budget Compliance** | `100%` (`< 4,000` tokens) | Deterministic truncation + CI failure. |
| **Prohibited Data Leakage (Canary PII/PHI Test)** | `0%` leakage (`100%` drop) | Immediate Red Stop + Security Ops alert. |
| **Archive Exclusion Check** | `0` chunks from `/_archive` | Hard-fail retrieval index build. |
