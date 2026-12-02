"""Regression checks for privacy truthfulness, legal accuracy, and pipeline consistency."""

from __future__ import annotations

from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parent.parent

DENIAL_MARKERS = (
    "no ",
    "not ",
    "never",
    "do not",
    "does not",
    "did not",
    "without",
    "neither",
    "nor",
    "repealed",
    "superseded",
)


def has_unnegated_claim(text: str, phrase: str) -> bool:
    """Return True only when phrase appears on a line without a denial marker."""
    needle = phrase.lower()
    for line in text.splitlines():
        lower = line.lower().replace("*", "")  # ignore markdown bold/italic, e.g. **not**
        if needle in lower and not any(marker in lower for marker in DENIAL_MARKERS):
            return True
    return False


def test_false_privacy_claims_removed():
    files = [
        SRC_ROOT / "PRIVACY.md",
        SRC_ROOT / "README.md",
        SRC_ROOT / "manifest.json",
        SRC_ROOT / "agents" / "reader" / "reader.md",
        SRC_ROOT / "agents" / "refiner" / "refiner.md",
        SRC_ROOT / "skills" / "_drafting_common" / "SKILL.md",
    ]
    false_claims = (
        "llm-blind",
        "three-layer privacy firewall",
        "zero data leaves the user's machine",
        "never leaves the user's machine",
        "underlying ai runtime never holds real values",
        "underlying ai never holds real values",
        "no real identifying data leaves the case folder",
    )
    for path in files:
        text = path.read_text(encoding="utf-8")
        for claim in false_claims:
            assert not has_unnegated_claim(text, claim), f"{path} still asserts '{claim}'"


def test_pecuniary_jurisdiction_and_thresholds_consistent():
    checked_files = [
        SRC_ROOT / "agents" / "verifier" / "verifier.md",
        SRC_ROOT / "agents" / "drafter" / "drafter.md",
        SRC_ROOT / "agents" / "reader" / "reader.md",
        SRC_ROOT / "skills" / "_consumer_drafting_base" / "SKILL.md",
        SRC_ROOT / "skills" / "state-commission-complaint-section-47-draft" / "SKILL.md",
        SRC_ROOT / "skills" / "ncdrc-complaint-section-58-draft" / "SKILL.md",
        SRC_ROOT / "skills" / "medical-negligence-complaint-draft" / "SKILL.md",
    ]
    for path in checked_files:
        text = path.read_text(encoding="utf-8")
        assert "together with the compensation claimed" not in text, path


def test_revisional_section_and_case_titles_and_predeposit_rules():
    rev_58 = (
        SRC_ROOT / "skills" / "consumer-revisional-application-section-58-draft" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "Section 58(1)(b)" in rev_58
    assert "Regulation 14(1)(i)" in rev_58
    assert "CPC Article 124" not in rev_58

    med_neg = (
        SRC_ROOT / "skills" / "medical-negligence-complaint-draft" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "National Insurance Co. Ltd. v. Pranay Sethi (2017) 16 SCC 680" in med_neg
    assert "Pranay Sethi v. Reshma" not in med_neg

    s41 = (
        SRC_ROOT / "skills" / "consumer-appeal-section-41-district-to-state-draft" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "second proviso to Section 41" in s41
    assert "whichever is less" not in s41

    s51 = (
        SRC_ROOT / "skills" / "consumer-appeal-section-51-state-to-ncdrc-draft" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "second proviso to Section 51(1)" in s51
    assert "whichever is less" not in s51
    assert "Section 51(2)" not in s51

    verifier = (SRC_ROOT / "agents" / "verifier" / "verifier.md").read_text(encoding="utf-8")
    assert "capped at ₹25,000" not in verifier
    assert "capped at ₹50,000" not in verifier


def test_mcpb_agents_mandatory_and_no_claude_code_bash():
    for agent_md in (SRC_ROOT / "agents").glob("*/*.md"):
        text = agent_md.read_text(encoding="utf-8")
        assert "pair_md_to_docx.sh" not in text, agent_md
        assert "${CLAUDE_PLUGIN_ROOT}" not in text, agent_md
        for line in text.splitlines():
            if line.startswith("allowed-tools:"):
                assert "Bash" not in line, agent_md

    for path in (
        SRC_ROOT / "agents" / "drafter" / "drafter.md",
        SRC_ROOT / "skills" / "_consumer_drafting_base" / "SKILL.md",
        SRC_ROOT / "skills" / "_drafting_common" / "SKILL.md",
    ):
        text = path.read_text(encoding="utf-8")
        assert "Pipeline-optionality" not in text, path
        assert "Stages 4–6 are OPTIONAL" not in text, path
