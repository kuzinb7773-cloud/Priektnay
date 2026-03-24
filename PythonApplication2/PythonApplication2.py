import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8000
ROOT_DIR = os.path.join(os.path.dirname(__file__), 'www')

def ensure_site():
    # create www folder and default pages if missing
    if not os.path.isdir(ROOT_DIR):
        os.makedirs(ROOT_DIR, exist_ok=True)

    # create index.html only if missing (main content edited separately)
    index_path = os.path.join(ROOT_DIR, 'index.html')
    if not os.path.isfile(index_path):
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write('<!doctype html>\n<html lang="ru">\n<head>\n  <meta charset="utf-8">\n  <title>Вагонное депо Самара</title>\n  <link rel="stylesheet" href="styles.css">\n</head>\n<body>\n  <h1>Вагонное депо Самара</h1>\n  <p>Добро пожаловать — страница создаётся автоматически.</p>\n</body>\n</html>')

    # create other sections/pages (placeholders)
    team_path = os.path.join(ROOT_DIR, 'team.html')
    if not os.path.isfile(team_path):
        with open(team_path, 'w', encoding='utf-8') as f:
            f.write('''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Наша команда — Вагонное депо Самара</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <h1 class="logo">Вагонное депо <span>Самара</span></h1>
      <nav class="nav">
        <a href="index.html">Главная</a>
        <a href="team.html">Наша команда</a>
        <a href="instructions.html">Инструктаж тесты</a>
        <a href="scheme.html">Схема депо</a>
      </nav>
    </div>
  </header>
  <main class="container">
    <h2>Наша команда</h2>
    <p>Страница в разработке — здесь будет информация о сотрудниках.</p>
  </main>
</body>
</html>
''')

    instr_path = os.path.join(ROOT_DIR, 'instructions.html')
    if not os.path.isfile(instr_path):
        with open(instr_path, 'w', encoding='utf-8') as f:
            f.write('''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Инструктаж тесты — Вагонное депо Самара</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <h1 class="logo">Вагонное депо <span>Самара</span></h1>
      <nav class="nav">
        <a href="index.html">Главная</a>
        <a href="team.html">Наша команда</a>
        <a href="instructions.html">Инструктаж тесты</a>
        <a href="scheme.html">Схема депо</a>
      </nav>
    </div>
  </header>
  <main class="container">
    <h2>Инструктаж / Тесты</h2>
    <p>Временная страница для инструктажей и тестов. Оформим позже.</p>
  </main>
</body>
</html>
''')

    scheme_path = os.path.join(ROOT_DIR, 'scheme.html')
    if not os.path.isfile(scheme_path):
        with open(scheme_path, 'w', encoding='utf-8') as f:
            f.write('''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Схема депо — Вагонное депо Самара</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <h1 class="logo">Вагонное депо <span>Самара</span></h1>
      <nav class="nav">
        <a href="index.html">Главная</a>
        <a href="team.html">Наша команда</a>
        <a href="instructions.html">Инструктажи, тесты</a>
        <a href="scheme.html">Схема депо</a>
      </nav>
    </div>
  </header>
  <main class="container">
    <h2>Схема депо</h2>
    <p>Здесь будет схема депо. Пока — заглушка.</p>
  </main>
</body>
</html>
''')

    # ensure styles.css exists (do not overwrite)
    styles_path = os.path.join(ROOT_DIR, 'styles.css')
    if not os.path.isfile(styles_path):
        with open(styles_path, 'w', encoding='utf-8') as f:
            f.write('/* basic styles */\nbody{font-family:Arial,Helvetica,sans-serif;margin:0;padding:20px}')

def run_server(port=PORT):
    ensure_site()
    os.chdir(ROOT_DIR)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
        url = f"http://127.0.0.1:{port}/"
        print(f"Serving at {url} (press Ctrl-C to stop)")
        try:
            webbrowser.open(url)
        except Exception:
            pass
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nServer stopped')

if __name__ == '__main__':
    # allow optional port override: python PythonApplication2.py 8080
    try:
        port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    except Exception:
        port = PORT
    run_server(port)
