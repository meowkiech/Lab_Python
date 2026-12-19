import sqlite3
from pathlib import Path
from html import escape


def quote_identifier(name):
    return '"' + name.replace('"', '""') + '"'


def build_er_model(db_path, output_path):
    path = Path(db_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(path)

    entities = []
    relations = []
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        tables = db.execute(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name NOT GLOB 'sqlite_*' ORDER BY name"
        ).fetchall()

        for (table,) in tables:
            name = quote_identifier(table)
            columns = db.execute(f"PRAGMA table_info({name})").fetchall()
            keys = db.execute(f"PRAGMA foreign_key_list({name})").fetchall()
            foreign_columns = {key[3] for key in keys}

            rows = []
            for _, column, kind, _, _, pk in columns:
                marks = []
                if pk:
                    marks.append("PK")
                if column in foreign_columns:
                    marks.append("FK")
                rows.append(f"<tr><td>{escape(column)}</td>"
                            f"<td>{escape(kind)}</td>"
                            f"<td>{', '.join(marks)}</td></tr>")
            entities.append(
                f"<section><h2>{escape(table)}</h2><table>"
                "<tr><th>Поле</th><th>Тип</th><th>Ключ</th></tr>"
                + "".join(rows) + "</table></section>")

            for key in keys:
                parent, source, target = key[2:5]
                target = target or "(PK)"
                relations.append(
                    f"<li>{escape(table)}.{escape(source)} → "
                    f"{escape(parent)}.{escape(target)}</li>")

    page = """<!DOCTYPE html><html lang="ru"><head>
<meta charset="UTF-8"><title>ER-модель</title>
<style>
body {font: 16px Arial; background:#eef2f6; color:#203040; padding:24px}
.grid {display:flex; flex-wrap:wrap; gap:20px; align-items:flex-start}
section {background:white; border:1px solid #aeb9c4; border-radius:8px;
overflow:hidden}
h2 {background:#315c89; color:white; margin:0; padding:12px}
table {border-collapse:collapse}
td,th {border-bottom:1px solid #ddd; padding:10px; text-align:left}
li {padding:6px}
</style></head><body><h1>ER-модель базы данных</h1><div class="grid">
"""
    page += "".join(entities) + "</div><h2>Связи (FK → связанное поле)</h2><ul>"
    page += "".join(relations) or "<li>Связей нет</li>"
    page += "</ul></body></html>"
    output = Path(output_path)
    output.write_text(page, encoding="utf-8")
    return output


def create_demo(path):
    with sqlite3.connect(path) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS authors (
                id INTEGER PRIMARY KEY, name TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY, title TEXT NOT NULL,
                author_id INTEGER REFERENCES authors(id));
            CREATE TABLE IF NOT EXISTS readers (
                id INTEGER PRIMARY KEY, name TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS loans (
                id INTEGER PRIMARY KEY,
                book_id INTEGER REFERENCES books(id),
                reader_id INTEGER REFERENCES readers(id),
                issue_date TEXT);
        """)


if __name__ == "__main__":
    try:
        path = input("Путь к базе SQLite (Enter — пример): ").strip().strip('"')
        if not path:
            path = Path(__file__).with_name("demo.sqlite3")
            create_demo(path)
        result = build_er_model(path, Path(path).with_name("er_model.html"))
        print("ER-модель сохранена:", result)
    except (OSError, sqlite3.Error) as error:
        print("Ошибка:", error)
