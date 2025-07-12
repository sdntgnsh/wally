fastapi-llm-tools/
│
├── app/
│   ├── main.py                    # FastAPI instance, startup events
│   ├── config.py                  # Settings (API keys, model config, etc.)
│   ├── dependencies.py            # Shared deps (auth, clients, etc.)
│   │
│   ├── api/                       # HTTP routes
│   │   ├── __init__.py
│   │   └── routes/
│   │       ├── chat.py            # POST /chat, main entrypoint
│   │       ├── tools.py           # POST /tools/{tool_name} (for testing)
│   │       └── health.py          # GET /health
│   │
│   ├── models/                    # Pydantic schemas
│   │   ├── chat.py
│   │   └── tool.py
│   │
│   ├── llm/                       # Core LLM integration
│   │   ├── provider.py            # OpenAI/Anthropic wrapper
│   │   ├── tool_call_handler.py   # LLM-to-tool dispatcher
│   │   └── prompt_templates.py    # System messages, instructions
│   │
│   ├── tools/                     # Tool definitions (modular, dynamic loading)
│   │   ├── __init__.py
│   │   ├── registry.py            # Auto-load & register tools
│   │   ├── base.py                # BaseTool (standard interface)
│   │   ├── calculator_tool/       # Tool 1
│   │   │   ├── tool.py            # Implements BaseTool
│   │   │   └── schema.py          # Tool input/output schema
│   │   ├── search_tool/           # Tool 2
│   │   │   ├── tool.py
│   │   │   └── schema.py
│   │   └── ...                    # Add more tools like plug-ins
│   │
│   ├── services/                  # Orchestration
│   │   └── chat_service.py        # Full loop: user ↔ LLM ↔ tools ↔ LLM ↔ user
│   │
│   ├── utils/
│   │   ├── logger.py
│   │   └── json_utils.py
│   │
│   └── constants/
│       └── defaults.py
│
├── tests/
│   ├── test_chat.py
│   ├── test_tool_registry.py
│   └── test_tools/
│       ├── test_calculator.py
│       └── test_search.py
│
├── .env
├── requirements.txt
├── README.md
└── Dockerfile
