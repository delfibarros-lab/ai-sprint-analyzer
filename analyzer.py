import google.generativeai as genai
import os

# 1. Configuración de la API
# Reemplaza 'TU_API_KEY' con tu clave de Google AI Studio
os.environ["GEMINI_API_KEY"] = "TU_API_KEY"
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

def analyze_retrospective(meeting_notes):
    model = genai.GenerativeModel('gemini-pro')
    
    # El "Prompt" es clave: le pedimos a la IA que actúe como un Project Manager
    prompt = f"""
    Act as a Technical Project Manager. Analyze the following Sprint Retrospective notes 
    and provide a structured report in English with:
    1. Team Sentiment (Positive, Neutral, or Negative).
    2. Top 3 Critical Blockers identified.
    3. Action Plan: 3 specific tasks for the next sprint with suggested roles.

    Notes:
    {meeting_notes}
    """
    
    response = model.generate_content(prompt)
    return response.text

# 2. Ejemplo de notas de una reunión (podes cambiarlas)
notes = """
- Delfina: The frontend is ready, but the API integration is slow.
- Dev 2: I had trouble with the database connection on Tuesday.
- Dev 3: We need better documentation for the new components.
- Team: We are happy with the progress but tired of the overtime.
"""

# 3. Ejecución
print("--- AI Sprint Retrospective Analysis ---")
analysis = analyze_retrospective(notes)
print(analysis)