from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import pandas as pd
from sqlalchemy.exc import IntegrityError
import requests

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///glossary.db'
db = SQLAlchemy(app)

# Model
class GlossaryTerm(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    term = db.Column(db.String(200), unique=True, nullable=False)
    definition = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

def export_glossary_to_excel(output_path: str = None):
    terms = GlossaryTerm.query.order_by(GlossaryTerm.created_at.desc()).all()
    rows = [{
        'Term': t.term,
        'Definition': t.definition,
        'Created At': t.created_at.strftime('%Y-%m-%d %H:%M:%S')
    } for t in terms]
    df = pd.DataFrame(rows)
    if output_path is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        output_path = os.path.join(base_dir, 'glossary.xlsx')
    # Ensure we always have columns even if no rows yet
    if df.empty:
        df = pd.DataFrame(columns=['Term', 'Definition', 'Created At'])
    df.to_excel(output_path, index=False)

def generate_definition_with_ai(term: str) -> str:
    """Generate a concise 2–3 sentence definition for the given term using Ollama (Llama model)."""
    # Ollama runs locally on http://localhost:11434 by default
    ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434')
    model = os.getenv('OLLAMA_MODEL', 'llama3.2')  # Default to llama3.2, can use llama2, llama3.1, etc.
    
    prompt = (
        f"Provide a clear, accurate, non-marketing definition for the NLP term '{term}'. "
        "Keep it concise (less than 3 sentences). If the term is ambiguous, define the most common NLP meaning. "
        "Respond with only the definition, no preamble."
    )
    
    try:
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
        response.raise_for_status()
        result = response.json()
        return result.get('response', '').strip()
    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            'Cannot connect to Ollama. Make sure Ollama is running (ollama serve) '
            f'and accessible at {ollama_url}'
        )
    except Exception as e:
        raise RuntimeError(f'Error generating definition: {str(e)}')

# Create database tables
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def index():
    # Redirect home to glossary
    return redirect(url_for('glossary'))

@app.route('/glossary', methods=['GET', 'POST'])
def glossary():
    page = request.args.get('page', 1, type=int)
    per_page = 10  # Show 10 terms per page
    term_val = ''
    definition_val = ''
    if request.method == 'POST':
        action = request.form.get('action', 'add')
        term_val = request.form.get('term', '').strip()
        definition_val = request.form.get('definition', '').strip()

        if action == 'generate':
            if not term_val:
                flash('Please enter a term to generate a definition.', 'warning')
            else:
                try:
                    definition_val = generate_definition_with_ai(term_val)
                    flash('AI-generated definition inserted. Review and click "Add Term" to save.', 'info')
                except RuntimeError as e:
                    flash(str(e), 'danger')
                except Exception as e:
                    flash('Failed to generate definition. Please try again or add it manually.', 'danger')
            terms = GlossaryTerm.query.order_by(GlossaryTerm.term.asc()).all()
            return render_template('glossary.html', terms=terms, term=term_val, definition=definition_val)

        # Default: add term
        if not term_val or not definition_val:
            flash('Both term and definition are required.', 'danger')
            return redirect(url_for('glossary'))
        try:
            new_term = GlossaryTerm(term=term_val, definition=definition_val)
            db.session.add(new_term)
            db.session.commit()
            print(f"✓ Term '{term_val}' added successfully to database")
            export_glossary_to_excel()
            flash('Term added and Excel updated.', 'success')
        except IntegrityError as e:
            db.session.rollback()
            print(f"✗ IntegrityError: {e}")
            flash('Term already exists. Please use a unique term or update it.', 'warning')
        except Exception as e:
            db.session.rollback()
            print(f"✗ Error adding term: {e}")
            flash(f'Error adding term: {str(e)}', 'danger')
        return redirect(url_for('glossary'))
    
    # Paginate terms - newest first
    pagination = GlossaryTerm.query.order_by(GlossaryTerm.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    terms = pagination.items
    return render_template('glossary.html', terms=terms, pagination=pagination, term=term_val, definition=definition_val)

@app.route('/edit_term/<int:term_id>', methods=['GET', 'POST'])
def edit_term(term_id):
    term = GlossaryTerm.query.get_or_404(term_id)
    if request.method == 'POST':
        action = request.form.get('action', 'save')
        new_term = request.form.get('term', '').strip()
        new_definition = request.form.get('definition', '').strip()
        
        if action == 'generate':
            if not new_term:
                flash('Please enter a term to generate a definition.', 'warning')
            else:
                try:
                    new_definition = generate_definition_with_ai(new_term)
                    flash('AI-generated definition inserted. Review and click "Save Changes" to update.', 'info')
                except RuntimeError as e:
                    flash(str(e), 'danger')
                except Exception as e:
                    flash('Failed to generate definition. Please try again or edit manually.', 'danger')
            return render_template('edit_term.html', term=term, new_term=new_term, new_definition=new_definition)
        
        # Save changes
        if not new_term or not new_definition:
            flash('Both term and definition are required.', 'danger')
            return redirect(url_for('edit_term', term_id=term_id))
        
        # Check if term name changed and if new name already exists
        if new_term != term.term:
            existing = GlossaryTerm.query.filter_by(term=new_term).first()
            if existing:
                flash('A term with that name already exists.', 'warning')
                return redirect(url_for('edit_term', term_id=term_id))
        
        term.term = new_term
        term.definition = new_definition
        db.session.commit()
        export_glossary_to_excel()
        flash('Term updated and Excel file refreshed.', 'success')
        return redirect(url_for('glossary'))
    
    return render_template('edit_term.html', term=term, new_term=term.term, new_definition=term.definition)

@app.route('/delete_term/<int:term_id>', methods=['POST'])
def delete_term(term_id):
    term = GlossaryTerm.query.get_or_404(term_id)
    db.session.delete(term)
    db.session.commit()
    export_glossary_to_excel()
    flash(f'Term "{term.term}" deleted and Excel updated.', 'success')
    return redirect(url_for('glossary'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
