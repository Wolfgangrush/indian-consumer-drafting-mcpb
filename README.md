<div align="center">

<img src="docs/banner.png" width="820"/>

**Six-agent drafting pipeline for India's Consumer Forums — District, State, and NCDRC.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

![license](https://img.shields.io/badge/license-MIT-green.svg)
![pipeline](https://img.shields.io/badge/pipeline-6--agent-blue)
![forums](https://img.shields.io/badge/forums-District%20%7C%20State%20%7C%20NCDRC-orange)
![format](https://img.shields.io/badge/format-MCPB-purple)

</div>


# wolfgang_rush — Indian Consumer Forum Drafting

**MCPB Desktop Extension** for drafting pleadings before District / State / National Consumer Disputes Redressal Commissions under the Consumer Protection Act 2019.

CPA 2019-compliant. Designed for Indian advocates using **Claude Desktop App**. Local-execution. Zero data collection.

> *Also available as a Claude Code Plugin:* *[github.com/Wolfgangrush/indian-consumer-drafting](https://github.com/Wolfgangrush/indian-consumer-drafting)*

---

## Case types (10)

### Original complaints

| Forum | Statutory anchor |
|---|---|
| District Consumer Forum | CPA 2019 Section 35 |
| State Consumer Commission | CPA 2019 Section 47 |
| NCDRC | CPA 2019 Section 58 |
| Medical-negligence | Jacob Mathew / Bolam framework |
| Product-liability | CPA 2019 Section 83 |
| Unfair-trade-practice | CPA 2019 |

### Appellate / revisional / execution

| Case type | Statutory anchor |
|---|---|
| Appeal District → State | CPA 2019 Section 41 |
| Appeal State → NCDRC | CPA 2019 Section 51 |
| Revisional application | CPA 2019 Section 58(1)(b) |
| Execution application | CPA 2019 Section 71 |

## Install

1. Claude Desktop App → **Settings → Extensions → Install Extension**
2. Select `wolfgang-indian-consumer-drafting.mcpb`
3. Enable

## System requirements

Claude Desktop App ≥ 0.10.0 · Python ≥ 3.10 · `pandoc` · `pdftotext` (optional)

## Tools

`list_case_types` · `get_case_type_format` · `get_agent_instructions` · `get_pleading_base` · `read_case_folder` · `save_draft_as_docx`

## Privacy

Zero data collection by the Publisher. Case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures; `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control. Canonical policy: **<https://wolfgangrush.github.io/privacy/>**


## Architecture · how the six agents work

This connector coordinates a strict six-agent pipeline:

| Agent | What it does | Output |
|---|---|---|
| **Reader** | Reads every input document. Extracts facts with per-document audit log. Uses `[Placeholder]` labels in `case-facts.md` as a drafting aid (not a privacy control). Notes any missing law PDFs without halting. | `case-facts.md` |
| **Format** | Loads the case-type-specific skill + bench/state/forum-config + pleading base. Maps Reader's facts into the format placeholders. | `format-shell.md` |
| **Drafter** | Writes the first complete draft — Cause Title, Statutory Opening, Synopsis, Statement of Facts, Grounds, Prayer, Verification, Counsel Block, Index, Annexure List. | `draft-v1.md` + `draft-v1.docx` |
| **Verifier** | Anti-hallucination firewall. Compares draft-v1 against case-facts.md fact-by-fact. Flags hallucinated dates, fabricated citations, unsupported assertions, orphan annexure markers, missing factual basis. | `verification-report.md` |
| **Refiner** | Applies every Verifier flag. Polishes language to formal Indian pleading register. Enforces Registry formatting. Strips AI-style markers. | `draft-v2.md` + `draft-v2.docx` |
| **Overseer** | Reads draft-v2 with opposing-counsel lens. Finds weak prayers, contradictory facts, attackable defects, missing limbs of argument. Suggests hardening. | `opposing-notes.md` + `final-draft.docx` |

The pipeline is **forced by the connector itself** — the `get_agent_instructions()` tool is the mandatory first call when you ask for a draft and returns an 11-step orchestration script that names every agent's tool call. The Drafter cannot legitimately produce final output without the Reader having saved `case-facts.md` first. The `save_artifact` tool's allow-list rejects standalone python-docx or JavaScript generator scripts.

→ **Full pipeline architecture: [wolfgangrush.github.io/mcpb/agents/](https://wolfgangrush.github.io/mcpb/agents/)**

## 🔒 Data flow & drafting placeholders

This connector does **not** perform automated pseudonymisation, does **not** run a three-layer privacy firewall, and does **not** perform local-only re-substitution. Any case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.

The `[Placeholder]` labels that Reader uses in `case-facts.md` (such as `[Petitioner-A]`, `[Respondent-B]`, `[Address-Placeholder]`, `[PAN-Placeholder]`, `[Amount-Placeholder]`) are a **drafting aid only, not a privacy control**, and `case-facts.md` is visible to downstream agents.

If confidentiality requires it, remove or mask client identifiers before loading documents. You can use the separate `pseudonymisation-gateway` repository by hand for that as an optional manual step before loading documents into this connector.

## ⚖️ DPDP Act 2023 — what this means for you

**Publisher position.** wolfgang_rush, in its capacity as software publisher, is **neither a Data Fiduciary nor a Data Processor** under the DPDP Act 2023 in respect of this connector. The MCP server runs on your machine. There is no wolfgang_rush server, no telemetry, no API endpoint that the publisher controls. Section 2(i) requires "determining purpose and means of processing" — wolfgang_rush determines neither.

**User position.** You — the advocate using this connector — are the **Data Fiduciary** for your own client's personal data. This was true before installing the connector and remains true after. Your obligations under Sections 4, 5, 6, 8, 9, 11, 13 of the DPDP Act 2023 continue independent of this connector.

**What the connector helps with.** The Reader's per-document audit log supports Section 8(8) (data accuracy). If you manually mask identifiers before loading documents (for example, using the separate `pseudonymisation-gateway` repository by hand), that supports your Section 8(5) (reasonable security safeguards) and minimisation (Section 8) posture. The Section 17(2)(a) exemption ("personal data processed for the purposes of any legal proceeding") substantially covers most everyday advocate processing.

**What the connector does not do.** It does not, by itself, satisfy any DPDP notice / consent / grievance-redressal obligation, nor does it prevent loaded document text from being sent to your AI model provider. Those remain yours to operationalise. It does not cover Anthropic's or Google's position as the LLM operator — that is governed by your model provider's own terms.

→ **Full DPDP applicability analysis: [wolfgangrush.github.io/mcpb/dpdp/](https://wolfgangrush.github.io/mcpb/dpdp/)**

## Multilingual install guides

[हिन्दी](https://wolfgangrush.github.io/mcpb/hi/) · [मराठी](https://wolfgangrush.github.io/mcpb/mr/) · [தமிழ்](https://wolfgangrush.github.io/mcpb/ta/) · [తెలుగు](https://wolfgangrush.github.io/mcpb/te/) · [বাংলা](https://wolfgangrush.github.io/mcpb/bn/) · [ગુજરાતી](https://wolfgangrush.github.io/mcpb/gu/) · [ಕನ್ನಡ](https://wolfgangrush.github.io/mcpb/kn/) · [ਪੰਜਾਬੀ](https://wolfgangrush.github.io/mcpb/pa/) · [മലയാളം](https://wolfgangrush.github.io/mcpb/ml/) · [اردو](https://wolfgangrush.github.io/mcpb/ur/)

## ⚠️ AI verification disclaimer · 🔒 Confidentiality notice

> **⚠️ AI can make mistakes — please verify the information before filing.**
> Every draft produced by this connector is a STARTING POINT. The Verifier
> agent runs an anti-hallucination firewall and the Overseer agent runs an
> opposing-counsel review, but neither replaces an advocate's independent
> verification of statutory references, citation accuracy, factual fidelity,
> and Registry-formatting compliance with the user's High Court / forum.
> The advocate filing the pleading remains responsible for the contents.
>
> **🔒 Confidentiality notice.** Case documents you load into this connector
> are sent to the AI model you use (Claude or Gemini), and the model sees
> real names, numbers, and figures. The `[Placeholder]` labels in
> `case-facts.md` are a drafting aid, **not** a privacy control. Remove or
> mask client identifiers before loading documents if confidentiality
> requires it (optionally using the separate `pseudonymisation-gateway`
> repository by hand as a manual step).

## Examples

Three example prompts that demonstrate core functionality. Full prompt text with expected tool sequence is in `SAMPLE-CASES/README.md`.

- *"Draft a District Consumer Commission complaint under Section 35 of the Consumer Protection Act 2019."*
- *"Draft a State Consumer Commission appeal under Section 41 of the Consumer Protection Act 2019."*
- *"Draft a National Consumer Commission revision petition under Section 58 of the Consumer Protection Act 2019."*

See `SAMPLE-CASES/README.md` for the full prompt text and the expected tool-call sequence the Anthropic reviewer can use to exercise the pipeline end-to-end.

## License

MIT.

## Publisher

**wolfgang_rush** — independent open-source legal-tech publisher. Contact: wolfgangrush@gmail.com

## Source

<https://github.com/Wolfgangrush/indian-consumer-drafting-mcpb>
