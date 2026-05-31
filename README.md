# OpenAI Agents SDK: Advanced Implementation Patterns

A comprehensive repository showcasing production-grade orchestration patterns using the **OpenAI Agent SDK**. This project serves as a technical blueprint for building, scaling, and securing multi-agent systems, tailored for **Applied AI Engineers** and LLM practitioners.

---

## 🚀 Key Technical Pillars

This repository is structured into specialized modules, each demonstrating a critical facet of modern AI Agent architecture:

### 1. **Multi-Agent Orchestration & Handoffs** (`/Custom_handoff`)
- **Dynamic Delegation**: Implements the `handoff` pattern to transfer control between specialized agents (e.g., General Assistant to Math Specialist).
- **Stateful Transitions**: Demonstrates `on_handoff` hooks to fetch/validate data from external databases before agent activation.
- **Handoff Filters**: Utilizing `handoff_filters` to prune toolsets during transitions, ensuring agents only have access to contextually relevant tools.

### 2. **Safety & Guardrails** (`/GuardRails`)
- **Input/Output Validation**: Implementation of `InputGuardrailTripwireTriggered` and `OutputGuardrailTripwireTriggered` to intercept unsafe prompts or hallucinations.
- **Deterministic Control**: Using specialized Guardrail agents to monitor and validate the conversation flow.

### 3. **Observability & Lifecycle Hooks** (`/Agent_hooks`)
- **Execution Interception**: Deep dive into `Runner` hooks to monitor agent performance, tool calls, and state transitions in real-time.
- **Tracing**: Integrated tracing configurations for debugging complex multi-turn interactions.

### 4. **Session & Persistence Management** (`/Session_management`)
- **SQLite Integration**: Utilizing `SQLiteSession` for long-term conversation persistence.
- **Async State Handling**: Robust patterns for managing concurrent user sessions and history retrieval.

### 5. **Extensible Tooling System** (`/Tool_behavior`)
- **Type-Safe Tools**: Leveraging `@function_tool` with strict Python type hints for reliable LLM tool-calling.
- **Functional Composition**: Building modular toolsets for arithmetic, API interactions, and data processing.

### 6. **Dynamic Context Injection** (`/Context`)
- **Runtime Metadata**: Patterns for injecting user-specific metadata (IDs, names, permissions) into the agent's execution context without bloating the prompt.

### 7. **Interactive UI Integration** (`/Tools_api_chainlit`)
- **Human-in-the-loop**: Bridging the SDK with **Chainlit** to create production-ready chat interfaces with streaming capabilities.

---

## 🛠 Tech Stack

- **Framework**: [OpenAI Agent SDK](https://github.com/openai/openai-agents)
- **Language**: Python 3.13+
- **Database**: SQLite (Session Persistence)
- **UI**: Chainlit
- **Environment Management**: `uv` (Recommended)
- **Configuration**: `python-decouple`

---

## 📦 Installation & Setup

Ensure you have [uv](https://github.com/astral-sh/uv) installed for optimal dependency management.

1. **Clone the repository**:
   ```bash
   git clone -b main https://github.com/S-Farhan05/Open_Ai_Agents-Sdk.git
   cd Open_Ai_Agents-Sdk
   ```

2. **Set up Environment Variables**:
   Create a `.env` file in the root or specific subdirectories:
   ```env
   OPENAI_API_KEY=your_api_key_here
   GEMINI_API_KEY=your_gemini_key_here (if using Google models)
   ```

3. **Install Dependencies**:
   ```bash
   uv sync
   ```

4. **Run an Example**:
   ```bash
   cd Custom_handoff
   python main.py
   ```

---

## 🎓 Learning Path for Applied AI Engineers

This repo is designed to be studied sequentially:
1. **Start** with `Agents_start` for basic SDK familiarity.
2. **Master Tools** in `Tool_behavior` and `Agents_asTools`.
3. **Understand State** through `Context` and `Session_management`.
4. **Learn Orchestration** in `Custom_handoff` and `Runner_methods`.
5. **Secure the System** using patterns in `GuardRails`.
6. **Observe & Debug** using `Agent_hooks`.

---

## 📄 License & Contribution
This repository is designed as an open-source technical resource for the AI Engineering community. Feel free to fork, experiment, and contribute to these implementation patterns. For professional inquiries or collaboration, please reach out via GitHub.

**Master the Orchestration. Build the Future.**
