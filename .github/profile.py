"""Writes README.md, README-ES.md and README-ZH.md. New project: add a row to ROWS and run it."""
import unicodedata
from pathlib import Path

SITE = "https://eyver.top/"
# kind, name, path on the site, then its description in English, Spanish and Chinese
ROWS = [
    ("WEB", "PORTFOLIO", "", "PERSONAL SITE", "SITIO PERSONAL", "个人网站"),
    ("APP", "BISEL", "p/bisel/", "GNOME DESKTOP LOOK", "ASPECTO PARA GNOME", "GNOME 桌面美化"),
    ("APP", "HUSH", "p/hush/", "PASSWORD MANAGER", "GESTOR DE CLAVES", "密码管理器"),
    ("APP", "COPAL", "p/copal/", "MEDIA SAVER", "GUARDA FOTOS Y VIDEO", "保存图片和视频"),
    ("APP", "JAY", "p/jay/", "TAB LINKS", "ENLACES DE PESTAÑAS", "标签页链接"),
    ("APP", "AVOW", "p/avow/", "VOICE STUDIO", "ESTUDIO DE VOZ", "配音工作室"),
    ("APP", "MONAD", "p/monad/", "COACHING APP", "APP PARA ENTRENADORES", "教练应用"),
]
LANGS = {
    "en": ("README.md", "FRONTEND ENGINEER", "CV", "EMAIL", "BRAND", "EN"),
    "es": ("README-ES.md", "INGENIERO FRONTEND", "CV", "CORREO", "MARCA", "ES"),
    "zh": ("README-ZH.md", "前端工程师", "简历", "邮箱", "品牌", "EN"),
}
NAMES = {"en": "ENGLISH", "es": "ESPAÑOL", "zh": "中文"}
WIDTH = 46
GAP = "&nbsp;" * 4


def width(text):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def fixed(text):
    return text.replace(" ", "&nbsp;")


for i, (lang, (file, role, cv, mail, brand, cv_lang)) in enumerate(LANGS.items()):
    rows = []
    for n, row in enumerate(ROWS):
        label, about = f"{row[0]} {n:02}: {row[1]}", row[3 + i]
        space = WIDTH - width(label) - width(about)
        assert space >= 2, f"Too long for one line: {label} {about}"
        rows.append(f'<a href="{SITE}{row[2]}">{fixed(label)}</a>{"&nbsp;" * space}{fixed(about)}')
    links = [
        (f"{SITE}assets/cv/eyvercc-CV-{cv_lang}.pdf", cv),
        ("mailto:eyvercc@gmail.com", mail),
        ("https://github.com/eyvercc/eyvercc.github.io/tree/main/marca", brand),
        *((LANGS[other][0], NAMES[other]) for other in LANGS if other != lang),
    ]
    footer = GAP.join(f'<a href="{url}"><b>{text}</b></a>' for url, text in links)
    (Path(__file__).parent.parent / file).write_text(f"""<p align="center">
  <img src="./.github/banner-{lang}.png" alt="eyvercc" width="100%">
</p>

<p align="center"><samp><b>{fixed(role)}</b>{GAP}<a href="{SITE}">EYVER.TOP</a></samp></p>

<p align="center"><samp>
{"<br>\n".join(rows)}
</samp></p>

<p align="center"><sub><samp>{footer}</samp></sub></p>
""", encoding="utf-8")
