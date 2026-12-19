import json
from pathlib import Path
from bs4 import BeautifulSoup
import soupsieve
import tinycss2


def get_selectors(rules):
    for rule in rules:
        if rule.type == "qualified-rule":
            # Запятые внутри функций CSS не разделяют селекторы.
            part = []
            for token in rule.prelude:
                if token.type == "literal" and token.value == ",":
                    yield tinycss2.serialize(part).strip()
                    part = []
                else:
                    part.append(token)
            yield tinycss2.serialize(part).strip()
        elif rule.type == "at-rule" and rule.content is not None:
            if rule.lower_at_keyword in ("media", "supports", "layer",
                                        "container", "scope"):
                nested = tinycss2.parse_rule_list(
                    rule.content, skip_comments=True, skip_whitespace=True)
                yield from get_selectors(nested)


def analyze_files(html_path, css_path):
    html = Path(html_path).read_text(encoding="utf-8-sig")
    css = Path(css_path).read_text(encoding="utf-8-sig")
    soup = BeautifulSoup(html, "html.parser")
    rules = tinycss2.parse_stylesheet(
        css, skip_comments=True, skip_whitespace=True)

    result = {}
    for selector in get_selectors(rules):
        if not selector or selector in result:
            continue
        try:
            tags = soup.select(selector)
        except (soupsieve.SelectorSyntaxError, NotImplementedError):
            # Например, ::before относится к псевдоэлементу.
            continue
        result[selector] = [
            [tag.name, tag.sourceline] for tag in tags
        ]
    return result


if __name__ == "__main__":
    try:
        html = input("Путь к HTML: ").strip().strip('"')
        css = input("Путь к CSS: ").strip().strip('"')
        result = analyze_files(html, css)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, UnicodeError) as error:
        print("Ошибка:", error)
