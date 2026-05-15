# AIZEN (A.I.Z.E.N.)

> Pronounced: **Aizen**

Your personal on-device AI agent. Runs locally — no cloud required.

Built on the OpenJarvis framework, rebranded as AIZEN.

---

## Prerequisites

- Python 3.10+
- macOS, Linux, or WSL2 on Windows
- [uv](https://astral.sh/uv) (package manager)
- [Ollama](https://ollama.ai) (local model runner)

---

## Setup (One Time)

```bash
# 1. Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# 3. Pull a starter model
ollama pull llama3.2

# 4. Clone AIZEN
git clone https://github.com/medhanshspidey-stack/A.I.Z.E.N.git
cd A.I.Z.E.N

# 5. Install dependencies
uv sync

# 6. Initialize
uv run aizen init --preset chat-simple
```

---

## Running AIZEN

```bash
# Chat
uv run aizen ask "Hello, AIZEN."

# Or activate the venv once and drop the 'uv run' prefix
source .venv/bin/activate
aizen ask "Hello, AIZEN."

# Check system health
aizen doctor

# Generate a morning briefing
aizen digest --fresh
```

---

## Available Presets

| Preset | Description |
|--------|-------------|
| `chat-simple` | Basic conversational agent |
| `deep-research` | Research assistant with web search |
| `code-assistant` | Coding companion |
| `morning-digest-mac` | Daily briefing (macOS) |
| `scheduled-monitor` | Scheduled task monitoring |

```bash
uv run aizen init --preset <preset-name>
```

---

## Optional: Connect External Services

```bash
# Gmail, Google Calendar, Google Drive
uv run aizen connect gdrive

# Index local documents for memory
uv run aizen memory index ./my-docs/
```

---

## License

Apache-2.0 — based on [OpenJarvis](https://github.com/open-jarvis/OpenJarvis)
