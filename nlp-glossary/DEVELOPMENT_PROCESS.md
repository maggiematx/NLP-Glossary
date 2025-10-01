# NLP Glossary (DS7337) - Development Process

## Project Overview
An AI-powered glossary management system for NLP terms with automatic definition generation using Llama 3.2 and automatic Excel export functionality.

---

## Development Journey

### Phase 1: Initial Setup & Foundation
**Starting Point: Existing Splitwise Codebase**

The project began with an existing Splitwise expense-tracking application that had:
- Flask web framework
- SQLAlchemy ORM for database management
- Bootstrap UI components
- Basic CRUD operations
- User, Expense, and ExpenseShare models

**Decision:** Rather than building from scratch, we leveraged the existing Flask infrastructure and added glossary functionality on top of it.

---

### Phase 2: Core Glossary Features

#### 2.1 Database Model Design
Created a new `GlossaryTerm` model with:
```python
class GlossaryTerm(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    term = db.Column(db.String(200), unique=True, nullable=False)
    definition = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
```

**Key Features:**
- Unique constraint on terms to prevent duplicates
- Text field for definitions (supports 2-3 sentences)
- Timestamp tracking for sorting and audit purposes

#### 2.2 Excel Export Functionality
Implemented automatic Excel export using pandas and openpyxl:
```python
def export_glossary_to_excel(output_path: str = None):
    terms = GlossaryTerm.query.order_by(GlossaryTerm.created_at.desc()).all()
    rows = [{
        'Term': t.term,
        'Definition': t.definition,
        'Created At': t.created_at.strftime('%Y-%m-%d %H:%M:%S')
    } for t in terms]
    df = pd.DataFrame(rows)
    df.to_excel(output_path, index=False)
```

**Benefits:**
- Automatic export after every add/edit/delete operation
- Always up-to-date Excel file (`glossary.xlsx`)
- Easy sharing and backup of glossary data

#### 2.3 Web Interface
Created a responsive Bootstrap-based UI with:
- Two-column layout: form on left, term list on right
- Add term form with validation
- Table view of existing terms with actions
- Flash messages for user feedback

---

### Phase 3: AI Integration with Ollama

#### 3.1 Why Ollama?
**Initial Consideration:** OpenAI API
- Requires API key management
- Costs money per request
- Data sent to external servers

**Final Choice:** Ollama + Llama 3.2
- ✅ Runs locally - no API keys needed
- ✅ Completely free
- ✅ Privacy - data stays on your machine
- ✅ Fast inference on local hardware
- ✅ Easy model switching

#### 3.2 Ollama Setup Process
```bash
# 1. Install Ollama (macOS)
# Downloaded from ollama.com

# 2. Pull Llama 3.2 model
ollama pull llama3.2

# 3. Start Ollama server
ollama serve  # Runs on http://localhost:11434
```

#### 3.3 AI Definition Generation Implementation
```python
def generate_definition_with_ai(term: str) -> str:
    ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434')
    model = os.getenv('OLLAMA_MODEL', 'llama3.2')
    
    prompt = (
        f"Provide a clear, accurate, non-marketing definition for the NLP term '{term}'. "
        "Keep it concise (less than 3 sentences). If the term is ambiguous, define the most common NLP meaning. "
        "Respond with only the definition, no preamble."
    )
    
    response = requests.post(
        f"{ollama_url}/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 200,
            }
        },
        timeout=30
    )
    return response.json().get('response', '').strip()
```

**Key Design Decisions:**
- Low temperature (0.2) for consistent, factual definitions
- Limit output to 200 tokens (~2-3 sentences)
- Clear prompt engineering to avoid preambles
- Error handling for connection issues

#### 3.4 UI Integration
Added "Generate with AI" button that:
1. Takes only the term as input (definition field optional)
2. Calls Ollama API
3. Pre-fills the definition field
4. Allows user to review/edit before saving

---

### Phase 4: Enhanced Features

#### 4.1 Edit & Delete Functionality
**Edit Feature:**
- Dedicated edit page (`/edit_term/<id>`)
- Pre-filled form with existing data
- "Regenerate with AI" option to get new definition
- Validation to prevent duplicate term names

**Delete Feature:**
- Inline delete button with confirmation dialog
- Automatic Excel update after deletion

#### 4.2 Pagination System
**Challenge:** Long lists become unwieldy

**Solution:** Implemented pagination with:
- 10 terms per page
- Previous/Next navigation
- Page number links
- "Showing X-Y of Z terms" counter
- Automatic appearance when >10 terms exist

```python
pagination = GlossaryTerm.query.order_by(
    GlossaryTerm.created_at.desc()
).paginate(page=page, per_page=10, error_out=False)
```

#### 4.3 Sorting Strategy
**Initial:** Alphabetical (A-Z)
**Final:** Newest first (reverse chronological)

**Reasoning:**
- Users want to see recently added terms first
- Easier to verify new additions
- More intuitive workflow

---

### Phase 5: Code Cleanup & Optimization

#### 5.1 Removing Legacy Splitwise Code
**Removed:**
- User, Expense, ExpenseShare models (~60 lines)
- add_expense() route and template
- Sample data initialization
- Dashboard and "Add Expense" navigation links

**Kept:**
- Flask app structure
- SQLAlchemy setup
- Bootstrap UI framework
- Base template and styling

#### 5.2 Database Migration
**Challenge:** Existing data in `splitwise.db`

**Solution:**
1. Created backup of existing data
2. Renamed database from `splitwise.db` to `glossary.db`
3. Migrated glossary_term table data using Python script
4. Verified all 4 terms successfully migrated

```python
# Migration script
old_db = sqlite3.connect('instance/splitwise.db')
new_db = sqlite3.connect('instance/glossary.db')
# Copy glossary_term data...
```

#### 5.3 UI Refinements
- Updated title to "NLP Glossary (DS7337)"
- Removed redundant navigation links
- Cleaned up navbar to show only brand name
- Improved table styling with bold term names

---

### Phase 6: Debugging & Fixes

#### 6.1 Form Submission Issue
**Problem:** "Generate with AI" button required definition field to be filled

**Root Cause:** HTML `required` attribute on definition textarea

**Solution:** JavaScript to dynamically remove/add `required` attribute based on button clicked:
```javascript
// Generate button: remove required
onclick="document.getElementById('definition').removeAttribute('required')"

// Add button: add required
onclick="document.getElementById('definition').setAttribute('required', 'required')"
```

#### 6.2 Database Initialization Issue
**Problem:** Terms showing "added" message but not appearing in list

**Root Cause:** Database tables not properly initialized

**Solution:**
- Added debug logging with print statements
- Reset database and ensured `db.create_all()` runs
- Added exception handling with detailed error messages

#### 6.3 Port Conflict
**Problem:** Port 5000 blocked by macOS AirPlay Receiver

**Solution:** Changed Flask port from 5000 to 5001:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)
```

---

## Technology Stack

### Backend
- **Flask 2.3.3** - Web framework
- **SQLAlchemy 2.0.21** - ORM for database operations
- **Flask-SQLAlchemy 3.1.1** - Flask integration for SQLAlchemy
- **Pandas 2.2.2** - Data manipulation for Excel export
- **Openpyxl 3.1.5** - Excel file writing
- **Requests 2.31.0** - HTTP client for Ollama API

### Frontend
- **Bootstrap 5.3.0** - UI framework
- **Jinja2** - Template engine
- **Vanilla JavaScript** - Form interactions

### AI/ML
- **Ollama** - Local LLM server
- **Llama 3.2** - Language model (3.2B parameters)

### Database
- **SQLite** - Lightweight file-based database

### Environment
- **Conda** - Python environment management
- **Python 3.11** - Programming language

---

## Development Environment Setup

### 1. Create Conda Environment
```bash
conda create -n glossary python=3.11 -y
conda activate glossary
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Install and Configure Ollama
```bash
# Install Ollama (macOS)
# Download from https://ollama.com

# Pull Llama model
ollama pull llama3.2

# Start Ollama server
ollama serve
```

### 4. Run the Application
```bash
python app.py
# Access at http://localhost:5001/glossary
```

---

## Key Features Implemented

### ✅ Core Functionality
- Add NLP terms with definitions
- View all terms in paginated list
- Edit existing terms
- Delete terms with confirmation
- Automatic Excel export on all operations

### ✅ AI Integration
- Generate definitions using Llama 3.2
- Local inference (no API keys needed)
- Configurable model selection
- Review/edit AI-generated content before saving

### ✅ User Experience
- Clean, responsive Bootstrap UI
- Flash messages for user feedback
- Pagination (10 terms per page)
- Newest terms appear first
- Edit and delete actions inline
- Confirmation dialogs for destructive actions

### ✅ Data Management
- SQLite database for persistence
- Automatic Excel export (glossary.xlsx)
- Unique term validation
- Timestamp tracking
- Data backup capabilities

---

## Challenges & Solutions

### Challenge 1: Choosing AI Provider
**Options Considered:**
- OpenAI API (GPT-4)
- Hugging Face Inference API
- Local Llama via Ollama

**Decision:** Ollama + Llama 3.2
- No costs or API keys
- Privacy-preserving
- Fast local inference
- Easy setup

### Challenge 2: Form Validation with AI Generation
**Problem:** Required fields prevented AI generation button from working

**Solution:** Dynamic JavaScript to toggle `required` attribute based on action

### Challenge 3: Database Migration
**Problem:** Moving from splitwise.db to glossary.db without losing data

**Solution:** Python migration script with proper error handling and verification

### Challenge 4: Port Conflicts
**Problem:** macOS AirPlay using port 5000

**Solution:** Changed to port 5001 in Flask configuration

### Challenge 5: Sorting Strategy
**Problem:** Alphabetical sorting made it hard to find recent additions

**Solution:** Changed to reverse chronological (newest first)

---

## Project Structure

```
splitwise/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── glossary.xlsx              # Auto-generated Excel export
├── instance/
│   └── glossary.db            # SQLite database
├── templates/
│   ├── base.html              # Base template with navbar
│   ├── glossary.html          # Main glossary page
│   └── edit_term.html         # Edit term page
├── static/
│   └── style.css              # Custom CSS (if any)
└── README.md                  # User documentation
```

---

## Future Enhancements (Potential)

### Short Term
- [ ] Search/filter functionality
- [ ] Export to other formats (PDF, Markdown, CSV)
- [ ] Bulk import from text files
- [ ] Categories/tags for terms

### Medium Term
- [ ] User authentication
- [ ] Multiple glossaries per user
- [ ] Collaborative editing
- [ ] Version history for terms

### Long Term
- [ ] REST API for programmatic access
- [ ] Mobile app
- [ ] Integration with note-taking apps
- [ ] AI-powered term suggestions based on context

---

## Lessons Learned

1. **Leverage Existing Code:** Starting with the Splitwise codebase saved significant setup time
2. **Local AI is Viable:** Ollama + Llama provides excellent results without API costs
3. **User Feedback is Critical:** Flash messages and confirmation dialogs improve UX
4. **Pagination is Essential:** Even small datasets benefit from pagination
5. **Debugging Tools Matter:** Print statements and error logging helped identify issues quickly
6. **Clean Code Matters:** Removing unused code improved maintainability
7. **Data Migration Needs Care:** Always backup before database changes

---

## Conclusion

This project successfully demonstrates:
- Building a practical NLP tool with modern web technologies
- Integrating local AI models for content generation
- Creating a user-friendly interface for knowledge management
- Implementing CRUD operations with proper data persistence
- Leveraging existing codebases for rapid development

The final application is a fully functional, AI-powered glossary management system that runs entirely locally, requires no API keys, and provides automatic Excel export for easy sharing and backup.

**Total Development Time:** ~3 hours (including debugging and refinements)
**Lines of Code:** ~190 lines (Python) + ~100 lines (HTML/Templates)
**Final Result:** Production-ready NLP glossary application

---

## Acknowledgments

- **Flask** - Excellent web framework for Python
- **Ollama** - Making local LLMs accessible and easy to use
- **Meta AI** - Llama 3.2 model
- **Bootstrap** - Rapid UI development
- **SQLAlchemy** - Powerful ORM for database operations

---

*Document created: October 1, 2025*
*Course: DS7337 - Natural Language Processing*
