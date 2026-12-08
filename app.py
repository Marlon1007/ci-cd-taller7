from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Taller CI/CD - Landing Page</title>
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: #f8fafc;
            color: #1e293b;
            line-height: 1.6;
        }
        header {
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            color: #ffffff;
            padding: 4rem 1.5rem;
            text-align: center;
        }
        header h1 {
            font-size: 2.5rem;
            margin-bottom: 1rem;
        }
        header p {
            font-size: 1.15rem;
            max-width: 600px;
            margin: 0 auto 2rem;
            opacity: 0.92;
        }
        .btn {
            display: inline-block;
            background-color: #ffffff;
            color: #1d4ed8;
            padding: 0.75rem 1.5rem;
            border-radius: 0.5rem;
            text-decoration: none;
            font-weight: 600;
            transition: background-color 0.2s ease;
        }
        .btn:hover {
            background-color: #e2e8f0;
        }
        main {
            max-width: 960px;
            margin: 3rem auto;
            padding: 0 1.5rem;
        }
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
        }
        .card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 0.75rem;
            padding: 1.5rem;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
        }
        .card h2 {
            font-size: 1.25rem;
            color: #1d4ed8;
            margin-bottom: 0.5rem;
        }
        footer {
            text-align: center;
            padding: 2rem 1.5rem;
            color: #64748b;
            font-size: 0.9rem;
            border-top: 1px solid #e2e8f0;
            margin-top: 3rem;
        }
    </style>
</head>
<body>
    <header>
        <h1>Taller de CI/CD con Flask</h1>
        <p>Ejemplo académico sencillo de una landing page desplegada con Python y Flask en el puerto 5000.</p>
        <a href="#caracteristicas" class="btn">Ver características</a>
    </header>

    <main id="caracteristicas">
        <section class="features">
            <div class="card">
                <h2>Integración Continua</h2>
                <p>Automatiza pruebas y validaciones en cada cambio del repositorio para mantener la calidad del código.</p>
            </div>
            <div class="card">
                <h2>Entrega Continua</h2>
                <p>Construye y empaqueta la aplicación de forma consistente y lista para desplegarse.</p>
            </div>
            <div class="card">
                <h2>Ligero con Flask</h2>
                <p>Microframework en Python ideal para prototipos rápidos, servicios web y ejemplos académicos.</p>
            </div>
        </section>
    </main>

    <footer>
        <p>Ejemplo académico &mdash; Aplicación Flask ejecutándose en el puerto 5000</p>
    </footer>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
