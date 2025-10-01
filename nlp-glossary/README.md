# NLP Glossary

An AI-powered glossary manager for NLP terms with automatic Excel export.

## Features

- Add NLP terms with definitions (2-3 sentences)
- AI-powered definition generation using Llama 3.2 (via Ollama)
- Automatic Excel export after each addition
- Clean, intuitive web interface
- Local LLM - no API keys needed, completely free

## Setup

### 1. Create conda environment
```bash
conda create -n glossary python=3.11 -y
conda activate glossary
```

### 2. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 3. Install and setup Ollama

**Install Ollama:**
- macOS/Linux: Download from [ollama.com](https://ollama.com)
- Or use Homebrew: `brew install ollama`

**Pull Llama model:**
```bash
ollama pull llama3.2
```

**Start Ollama:**
```bash
ollama serve
```
Or just open the Ollama app—it auto-starts the server.

### 4. Run the application
```bash
python app.py
```

### 5. Open in browser
Go to `http://localhost:5001/glossary`

## Usage

1. **Add Term Manually**: Enter a term and definition, then click "Add Term"
2. **Generate with AI**: Enter just the term, click "Generate with AI", and Llama will create the definition
3. **Auto Excel Export**: After each addition, `glossary.xlsx` is automatically updated in the project root
4. **Uniqueness**: Terms must be unique—duplicates will show a warning

## Configuration (optional)

Change the Ollama model or URL:
```bash
export OLLAMA_MODEL=llama3.1  # Use a different model
export OLLAMA_URL=http://your-server:11434  # Use remote Ollama
python app.py
```

## Future Improvements

- Term editing and deletion
- Search and filter terms
- CSV import/export
- Categories/tags for terms
- Bulk import from text files
- Export to other formats (PDF, Markdown)

## License

This project is open source and available under the MIT License.

