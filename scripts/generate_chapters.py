import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, 'data', 'chapters.json')

def load_data():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def create_teoria(chapter):
    path = os.path.join(BASE_DIR, chapter['path'])
    os.makedirs(path, exist_ok=True)
    
    file_path = os.path.join(path, 'teoria.html')
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        print(f"Skipping existing non-empty: {file_path}")
        return

    # Generate sections from topics
    sections_html = ""
    for topic in chapter['topics']:
        if topic.get('type') not in ['lab', 'quiz']:
            sections_html += f"""
            <section id="{topic['id']}">
                <h2 class="section-title">{topic['title']}</h2>
                <div class="card mt-lg p-lg">
                    <p>Contenido pendiente de desarrollo.</p>
                </div>
            </section>
            """

    content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{chapter['title']} | Fundamentos Digitales</title>
    <link rel="stylesheet" href="../../css/main.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
    <style>
        .page-layout {{ display: flex; min-height: calc(100vh - 73px); }}
        .content-area {{ flex: 1; padding: var(--spacing-lg); max-width: 800px; margin: 0 auto; }}
        .section-title {{ color: var(--primary); margin-top: var(--spacing-xl); padding-bottom: var(--spacing-sm); border-bottom: 2px solid var(--border); }}
    </style>
</head>
<body>
    <div id="navbar-container"></div>
    <div class="page-layout">
        <div id="sidebar-container"></div>
        <main class="content-area fade-in">
            <h1>{chapter['title']}</h1>
            {sections_html}
            <div class="flex justify-between mt-lg">
                <a href="../../dashboard.html" class="btn btn-outline">Dashboard</a>
                <a href="laboratorio.html" class="btn btn-primary">Ir al Laboratorio →</a>
            </div>
        </main>
    </div>
    <script src="../../js/app.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', () => {{
            App.init({{ root: '../..' }});
        }});
    </script>
</body>
</html>"""
    
    with open(file_path, 'w') as f:
        f.write(content)
    print(f"Created: {file_path}")

def create_lab(chapter):
    path = os.path.join(BASE_DIR, chapter['path'])
    file_path = os.path.join(path, 'laboratorio.html')
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        print(f"Skipping existing non-empty: {file_path}")
        return

    content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Laboratorio: {chapter['title']} | Fundamentos Digitales</title>
    <link rel="stylesheet" href="../../css/main.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
    <style>
        .page-layout {{ display: flex; min-height: calc(100vh - 73px); }}
        .content-area {{ flex: 1; padding: var(--spacing-lg); max-width: 1000px; margin: 0 auto; }}
        iframe {{ width: 100%; height: 500px; border: none; border-radius: var(--radius-md); box-shadow: var(--shadow-md); }}
    </style>
</head>
<body>
    <div id="navbar-container"></div>
    <div class="page-layout">
        <div id="sidebar-container"></div>
        <main class="content-area fade-in">
            <h1>Laboratorio: {chapter['title']}</h1>
            <p>Espacio para experimentación práctica.</p>
            <div class="card mt-lg" style="height: 400px; display: flex; align-items: center; justify-content: center; background: #f1f5f9;">
                <p>Simulador en construcción 🚧</p>
            </div>
            <div class="flex justify-between mt-lg">
                <a href="teoria.html" class="btn btn-outline">← Volver a Teoría</a>
                <a href="quiz.html" class="btn btn-primary">Realizar Quiz →</a>
            </div>
        </main>
    </div>
    <script src="../../js/app.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', () => {{
            App.init({{ root: '../..' }});
        }});
    </script>
</body>
</html>"""
    with open(file_path, 'w') as f:
        f.write(content)
    print(f"Created: {file_path}")

def create_quiz(chapter):
    path = os.path.join(BASE_DIR, chapter['path'])
    file_path = os.path.join(path, 'quiz.html')
    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
        print(f"Skipping existing non-empty: {file_path}")
        return

    content = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Quiz: {chapter['title']} | Fundamentos Digitales</title>
    <link rel="stylesheet" href="../../css/main.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
    <style>
        .page-layout {{ display: flex; min-height: calc(100vh - 73px); }}
        .content-area {{ flex: 1; padding: var(--spacing-lg); max-width: 800px; margin: 0 auto; }}
    </style>
</head>
<body>
    <div id="navbar-container"></div>
    <div class="page-layout">
        <div id="sidebar-container"></div>
        <main class="content-area fade-in">
            <h1>Autoevaluación: {chapter['title']}</h1>
            <div id="quiz-container" class="card mt-lg">
                <p>Cargando preguntas...</p>
            </div>
            <div class="flex justify-between mt-lg">
                <a href="laboratorio.html" class="btn btn-outline">← Volver al Laboratorio</a>
                <a href="../../dashboard.html" class="btn btn-primary">Finalizar Capítulo</a>
            </div>
        </main>
    </div>
    <script src="../../js/app.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', () => {{
            App.init({{ root: '../..' }});
            document.getElementById('quiz-container').innerHTML = `
                <div class="p-4">
                    <h3>Pregunta de Ejemplo</h3>
                    <p class="mb-4">¿Pregunta sobre {chapter['title']}?</p>
                    <div class="flex flex-col gap-sm">
                        <button class="btn btn-outline justify-start">Opción A</button>
                        <button class="btn btn-outline justify-start">Opción B</button>
                    </div>
                </div>
            `;
        }});
    </script>
</body>
</html>"""
    with open(file_path, 'w') as f:
        f.write(content)
    print(f"Created: {file_path}")

def main():
    chapters = load_data()
    for chapter in chapters:
        if chapter['id'] == 'intro':
            # Intro might need special handling, but let's treat it as generic for now
             create_teoria(chapter) # Intro usually doesn't have lab/quiz in the same way, but let's stick to pattern or skip
             # The user structure for intro was just topics.
             pass
        else:
            create_teoria(chapter)
            create_lab(chapter)
            create_quiz(chapter)

    # Handle intro specifically if needed, but 'intro' in json has path 'chapters/intro'.
    # We should probably generate it too.
    intro = next((c for c in chapters if c['id'] == 'intro'), None)
    if intro:
        create_teoria(intro)

if __name__ == "__main__":
    main()
