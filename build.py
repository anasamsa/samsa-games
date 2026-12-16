"""Landing de Samsa Games. Estética vitrina: _base + _ia + _show + _games + _body.html -> index.html"""
from pathlib import Path
H = Path(__file__).parent
css = "\n".join((H/f).read_text() for f in ["_base.css", "_ia.css", "_show.css", "_games.css"])
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap">\n'
head = ('<title>Samsa Games · Juegos con universo propio</title>\n<meta name="robots" content="noindex">\n'
        '<meta name="description" content="Creatividad y producción para iGaming: slots, diseño y animación, contenido promocional e IPs transmedia.">\n'
        + FONT + f'<style>\n{css}\n</style>\n')
(H/"index.html").write_text('<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + head + '</head>\n<body>\n' + (H/"_body.html").read_text() + '\n</body>\n</html>\n')
print("ok")
