# Zecpath AI Engine

This repository houses the specialized AI microservices and pipelines driving the Zecpath automated hiring platform.

## 📂 Project Layout
```
ai_engine/
├── ats_engine/      # Resume parsing, skill extraction, and candidate scoring AI
├── data/            # Mock data, models, and reference datasets
├── interview_ai/    # Generative AI models for technical & behavioral interviewing
├── parsers/         # Data parsers (PDF, image, audio transcription)
├── scoring/         # Match scoring, salary negotiation, and final decision logic
├── screening_ai/    # Automated voice call AI and NLP-based intent recognition
├── tests/           # Pytest suite for unit/integration testing
└── utils/           # Shared utilities (logging, core algorithms, database wrappers)
```

## 🛠 Setup Instructions
1. **Python Environment**: Managed via standard `venv`. Python 3.10+ recommended.
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or .\venv\Scripts\activate on Windows
   ```

2. **Dependencies**: (To be detailed in requirements.txt)
   ```bash
   pip install pytest python-dotenv structlog pydantic
   ```

3. **Running Tests**:
   Ensure `pytest` is used at the root level so that imports resolve properly.
   ```bash
   python -m pytest tests/
   ```

## 📝 Code Standards & Logging
- **Logging**: Use the pre-configured structured logger in `utils.logger` for all files. This ensures log formatting is easily searchable across JSON indices (e.g., in a production ELK/Datadog stack).
- **Docstrings**: We adhere to the standard Sphinx/Google format for describing functions, inputs, and outputs.
- **Type Checking**: Employ Python's typing hints heavily. `Pydantic` models should be used on all inputs bridging between AI systems and backend data models.
