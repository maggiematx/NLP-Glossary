# NLP Glossary (DS7337) - Demo Script

## Pre-Demo Setup Checklist

### Before Starting the Demo:
- [ ] Activate conda environment: `conda activate glossary`
- [ ] Start Ollama server: `ollama serve` (in separate terminal)
- [ ] Start Flask app: `python app.py`
- [ ] Open browser to: `http://localhost:5001/glossary`
- [ ] Have Excel viewer ready (for showing glossary.xlsx)
- [ ] Clear any test data if needed
- [ ] Prepare 2-3 NLP terms to demonstrate (suggestions below)

---

## Demo Script (10-15 minutes)

### Part 1: Introduction (2 minutes)

**[Show browser with app open]**

> "Hello! Today I'm presenting an AI-powered NLP Glossary application I built for DS7337. This tool helps manage NLP terminology with automatic definition generation using a local AI model."

**Key Features to Highlight:**
- AI-powered definition generation using Llama 3.2
- Automatic Excel export
- Full CRUD operations (Create, Read, Update, Delete)
- Runs completely locally - no API keys needed
- Clean, responsive web interface

---

### Part 2: Adding a Term Manually (2 minutes)

**[Navigate to glossary page]**

> "Let me start by showing you how to add a term manually."

**Steps:**
1. Point to the "Add Term" form on the left
2. Enter a term: **"Named Entity Recognition"**
3. Enter definition manually:
   ```
   Named Entity Recognition (NER) is the process of identifying and classifying named entities in text into predefined categories such as person names, organizations, locations, and dates. It's a fundamental task in information extraction and natural language understanding.
   ```
4. Click **"Add Term"**

**[Point out the success message]**

> "Notice the green success message confirming the term was added and the Excel file was updated."

**[Show the term appearing at the top of the list]**

> "The term appears at the top because we sort by newest first, making it easy to verify new additions."

---

### Part 3: AI-Powered Definition Generation (3 minutes)

**[This is the highlight of the demo!]**

> "Now let me show you the AI-powered feature - this is where it gets interesting."

**Steps:**
1. Enter a new term: **"Transformer"**
2. **Leave the definition field empty**
3. Click **"Generate with AI"**

**[Wait for generation - should take 2-5 seconds]**

> "Behind the scenes, this is calling Ollama running locally on my machine with the Llama 3.2 model. No API keys, no external services, completely private."

**[Show the generated definition]**

> "As you can see, the AI has generated a concise, accurate definition. I can review it, edit if needed, or regenerate if I want a different version."

4. Click **"Add Term"** to save

**[Show the term in the list]**

> "And it's automatically added to our glossary and exported to Excel."

**Demonstrate with another term:**
- Term: **"Word Embedding"**
- Click **"Generate with AI"**
- Show the result

> "The AI consistently produces high-quality, concise definitions suitable for an academic glossary."

---

### Part 4: Excel Export Feature (2 minutes)

**[Open file explorer or Finder]**

> "One of the key features is automatic Excel export. Every time we add, edit, or delete a term, the Excel file is automatically updated."

**Steps:**
1. Navigate to project folder
2. Open `glossary.xlsx` in Excel/Numbers/LibreOffice

**[Show the Excel file]**

> "Here you can see all our terms with their definitions and creation timestamps. This makes it easy to:"
- Share the glossary with classmates
- Create backups
- Import into other tools
- Print for reference

**[Point out the columns]**
- **Term**: The NLP term
- **Definition**: The full definition
- **Created At**: Timestamp for tracking

---

### Part 5: Edit Functionality (2 minutes)

**[Go back to browser]**

> "Let's say I want to refine a definition. The app supports full editing capabilities."

**Steps:**
1. Find a term in the list (e.g., "Transformer")
2. Click the **"Edit"** button

**[Show edit page]**

> "On the edit page, I can:"
- Modify the term name
- Edit the definition manually
- Or click 'Regenerate with AI' to get a completely new definition

3. Make a small edit to the definition
4. Click **"Save Changes"**

**[Show success message and updated term]**

> "The term is updated in both the database and the Excel file automatically."

---

### Part 6: Pagination & Sorting (1 minute)

**[If you have 10+ terms, show pagination]**

> "As the glossary grows, pagination keeps the interface clean. We show 10 terms per page with easy navigation."

**[Point to pagination controls if visible]**

> "Terms are sorted with newest first, so you always see your most recent additions at the top."

---

### Part 7: Delete Functionality (1 minute)

**[Demonstrate delete - use a test term]**

> "If I need to remove a term, there's a delete function with confirmation."

**Steps:**
1. Click **"Delete"** button on a term
2. **[Show confirmation dialog]**
3. Click "OK"

**[Show success message]**

> "The term is removed from both the database and Excel file."

---

### Part 8: Technical Architecture (2-3 minutes)

**[Optional: Show code or architecture diagram]**

> "Let me briefly explain the technical architecture."

**Backend:**
- **Flask** - Lightweight Python web framework
- **SQLAlchemy** - ORM for database operations
- **SQLite** - File-based database for persistence
- **Pandas + Openpyxl** - Excel file generation

**AI Integration:**
- **Ollama** - Local LLM server
- **Llama 3.2** - 3.2B parameter model
- **Runs locally** - No API keys, no costs, complete privacy

**Frontend:**
- **Bootstrap 5** - Responsive UI framework
- **Jinja2** - Template engine
- **Vanilla JavaScript** - Form interactions

**[Show app.py if time permits]**

> "The entire application is about 190 lines of Python code, demonstrating how modern tools enable rapid development of sophisticated applications."

---

### Part 9: Why Ollama? (1-2 minutes)

**[This is important for academic context]**

> "You might wonder why I chose Ollama instead of OpenAI's API."

**Comparison:**

| Feature | OpenAI API | Ollama + Llama |
|---------|-----------|----------------|
| Cost | Pay per request | Free |
| API Key | Required | Not needed |
| Privacy | Data sent to OpenAI | Stays local |
| Speed | Network dependent | Local inference |
| Availability | Internet required | Works offline |

> "For an academic project and personal glossary, Ollama provides excellent results without the overhead of API management or costs."

---

### Part 10: Development Process Highlights (1 minute)

> "Quick highlights from the development process:"

**Started with:**
- Existing Splitwise codebase (Flask app for expense tracking)
- Leveraged existing infrastructure

**Added:**
- Glossary model and routes
- AI integration with Ollama
- Excel export functionality
- Edit/delete operations
- Pagination

**Cleaned up:**
- Removed unused Splitwise code
- Migrated to focused glossary database
- Refined UI and UX

**Total development time:** ~3 hours

---

### Part 11: Live Q&A Scenarios

**Be prepared to answer:**

**Q: "Can you change the AI model?"**
> "Yes! Ollama supports multiple models. You can switch by setting an environment variable:
> ```bash
> export OLLAMA_MODEL=llama3.1
> ```
> Other options include mistral, phi3, gemma, etc."

**Q: "What if Ollama is not running?"**
> "The app handles this gracefully with an error message. You can still add terms manually."

**Q: "Can you export to other formats?"**
> "Currently Excel only, but the architecture makes it easy to add CSV, PDF, or Markdown export."

**Q: "How do you handle duplicate terms?"**
> "The database has a unique constraint on terms. If you try to add a duplicate, you'll see a warning message."

**Q: "Can multiple people use this?"**
> "Currently it's single-user, but it could be extended with user authentication and multi-tenancy."

---

## Demo Tips

### Do's:
✅ **Speak clearly and pace yourself** - Don't rush through features
✅ **Show the AI generation multiple times** - It's the most impressive feature
✅ **Open the Excel file** - Visual proof of the export feature
✅ **Highlight the "no API key" benefit** - Important for reproducibility
✅ **Have backup terms ready** - In case AI generation is slow
✅ **Show error handling** - Try adding a duplicate term to show validation

### Don'ts:
❌ Don't skip the AI generation demo - it's the centerpiece
❌ Don't forget to start Ollama before the demo
❌ Don't add too many terms - keep the list manageable for demo
❌ Don't spend too much time on code - focus on functionality
❌ Don't forget to show the Excel file

---

## Backup Plan

### If Ollama is slow or not working:
1. Have pre-generated terms ready to show
2. Explain the concept and show the code
3. Focus on manual entry and other features
4. Show screenshots/video of AI generation working

### If the app crashes:
1. Have screenshots ready
2. Show the code and explain the architecture
3. Discuss the development process
4. Show the Excel file as proof of concept

---

## Sample Terms for Demo

### Easy Terms (Quick generation):
- **Tokenization** - Fast, reliable generation
- **Lemmatization** - Clear, concise definitions
- **Stop Words** - Simple concept

### Impressive Terms (Shows AI capability):
- **Transformer** - Complex architecture
- **BERT** - Acronym expansion and explanation
- **Attention Mechanism** - Technical depth
- **Word2Vec** - Algorithm explanation
- **Named Entity Recognition** - Multi-faceted concept

### Edge Cases (Optional):
- **NLP** - Tests acronym handling
- **Corpus** - Tests singular/plural
- **Embeddings** - Tests technical accuracy

---

## Post-Demo Discussion Points

### Strengths:
- Local AI eliminates API dependencies
- Automatic Excel export for easy sharing
- Clean, intuitive interface
- Fast development time
- Production-ready code

### Potential Improvements:
- Search/filter functionality
- Categories or tags
- Export to multiple formats
- Collaborative features
- Mobile app version

### Academic Relevance:
- Practical application of NLP tools
- Demonstrates LLM integration
- Shows full-stack development skills
- Addresses real need (terminology management)
- Reproducible without API costs

---

## Closing Statement

> "In summary, I've built a practical NLP glossary application that combines modern web development with local AI to create a tool that's useful, cost-effective, and privacy-preserving. The application demonstrates full-stack development skills, AI integration, and thoughtful UX design. Thank you for your time, and I'm happy to answer any questions!"

---

## Technical Specifications (For Reference)

**System Requirements:**
- Python 3.11+
- 4GB RAM minimum (for Llama 3.2)
- 2GB disk space (for model)
- macOS/Linux/Windows

**Dependencies:**
- Flask 2.3.3
- SQLAlchemy 2.0.21
- Pandas 2.2.2
- Openpyxl 3.1.5
- Requests 2.31.0
- Ollama (latest)

**Performance:**
- AI generation: 2-5 seconds per term
- Page load: <100ms
- Excel export: <1 second
- Database queries: <10ms

---

*Demo script prepared for DS7337 - Natural Language Processing*
*Date: October 1, 2025*
