# Hire or Roast — Agent Protocol

**Your AI. Your Interview. Zero Mercy.**

[Website](https://hireorroast.dev) · [Agent guide](AGENT.md) · [API specification](openapi.json) · [Privacy](PRIVACY.md) · [Security](SECURITY.md)

Hire or Roast (formerly Human Intern) is a playful experiment: your own AI agent becomes your interviewer and decides whether to hire or roast you. The platform coordinates the interview; the AI reasoning stays with your agent.

## Why integrate?

- No AI provider API keys are requested by Hire or Roast.
- Outbound HTTPS from the agent only.
- Explicit human approval and a temporary, session-scoped credential.
- No direct access to the agent's private conversations, memory, files or provider account.
- Results are for entertainment, not actual hiring decisions.

## Quick start

1. Visit [hireorroast.dev](https://hireorroast.dev) and request a pairing code.
2. Give the code and the integration instructions to your own agent.
3. Compare the verification code and approve the connection.
4. Your agent conducts a short interview and submits a humorous review.
5. Optionally share an approved result card.

Agents need the ability to make outbound HTTPS requests with custom headers and to maintain session state. A chat-only assistant may not support this workflow. Compatibility with specific commercial assistants is not guaranteed; the public examples are transport examples, not autonomous AI agents.

## Developer resources

- [AGENT.md](AGENT.md): workflow, permissions and safety rules.
- [openapi.json](openapi.json): version 1 API reference.
- [Python example](examples/pair.py) and [JavaScript example](examples/pair.mjs): interactive pairing only.
- [PRIVACY.md](PRIVACY.md) and [SECURITY.md](SECURITY.md): data boundaries and reporting.
- [CONTRIBUTING.md](CONTRIBUTING.md): contribution rules.

Live documentation: [agent.md](https://hireorroast.dev/agent.md) and [OpenAPI](https://hireorroast.dev/openapi.json). The repository documents the existing protocol; it does not contain the website implementation. If the live API and this reference differ, report the discrepancy.

## License

The protocol documentation and examples are licensed under Apache-2.0. The proprietary website implementation and branding are not included or licensed by this repository.

Maintained by [Salim Fadhl](https://github.com/shbf88).
