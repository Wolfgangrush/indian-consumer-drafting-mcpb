# Privacy Policy

This connector follows the canonical wolfgang_rush privacy policy.

**Full text:** <https://wolfgangrush.github.io/privacy/>

## Summary

- **Data collected:** none
- **Server operated by Publisher:** none
- **Telemetry / analytics:** none
- **Third-party sharing:** none
- **Data retention:** none

The MCP server runs locally on the user's machine, and the Publisher (wolfgang_rush) never receives any user data. However, any case documents you load via `read_case_folder` or attach in chat are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.

## Claude memory · chat history · uploaded files

This connector does **not** read, query, or extract data from Claude memory, chat history, conversation summaries, or user-uploaded files. It operates **only** on files the user explicitly places in the case-folder argument passed to its tools (`read_case_folder(path)` and equivalents).

## Data flow & drafting placeholders

This connector does **not** perform automated pseudonymisation or local-only re-substitution. The `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control — the AI model you use sees real names, numbers, and figures from loaded documents. If confidentiality requires it, remove or mask client identifiers before loading documents; you can use the separate `pseudonymisation-gateway` repository by hand as an optional manual step.

## Contact

wolfgangrush@gmail.com
