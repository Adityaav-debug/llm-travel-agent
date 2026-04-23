# LLM Travel Agent (Ollama Function Calling)

A locally-running AI travel assistant that uses **Ollama function calling** to decide when to invoke real/mock APIs — no cloud required.

## 🚀 Features

- LLM autonomously decides when to call APIs (function calling)
- Real weather data via [Open-Meteo](https://open-meteo.com/) (free, no API key needed)
- Flight status (mock API for demo purposes)
- Runs fully locally using [Ollama](https://ollama.com)

## 🗂️ Project Structure

```
llm-travel-agent/
├── main.py          # Entry point & agent loop
├── llm.py           # Ollama API communication
├── tools.py         # External API functions
├── tool_schema.py   # Tool definitions (JSON schemas for LLM)
├── config.py        # Config constants
├── requirements.txt
└── README.md
```

## ⚙️ Setup

### 1. Install Ollama
Download from https://ollama.com and follow the installation guide for your OS.

### 2. Pull the model
```bash
ollama pull llama3
```

### 3. Start Ollama server
```bash
ollama serve
```

### 4. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the agent
```bash
python main.py
```

## 🧪 Example Prompts

```
Ask: What's the weather in Bangalore?
Ask: What's the weather in London?
Ask: Is flight AI202 on time?
Ask: Tell me the status of flight EK500
```

## 🧠 Architecture

```
User Input
    │
    ▼
  LLM (llama3 via Ollama)
    │
    ├─ No tool needed → Direct answer
    │
    └─ Tool call decided
           │
           ▼
       Tool Execution (tools.py)
           │
           ▼
       Result injected back into conversation
           │
           ▼
       LLM generates final human-readable response
           │
           ▼
       Output to User
```

## 📝 Notes

- The weather tool supports: `Bangalore`, `London`, `New York` (defaults to Bangalore for unknown cities)
- Flight status is mocked — replace `get_flight_status` in `tools.py` with a real API call as needed
- To change the model, update `MODEL_NAME` in `config.py`
