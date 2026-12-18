# ruff: noqa: RUF001
"""Середовище агента: перевірені відомості про техніки тест-дизайну

Детермінований код без LLM. Джерела фактів:
1. ISO/IEC/IEEE 29119-4:2015 "Software and systems engineering — Software testing — Part 4: Test techniques", Розділ 5.2 "Specification-Based Test Design Techniques"
2. ISTQB® Certified Tester Foundation Level (CTFL) Syllabus v4.0 (2023), Розділ 4.2 "Black-Box Test Techniques".
"""

TEST_TECHNIQUES: dict[str, str] = {
    "equivalence-partitioning": (
        "Класи еквівалентності: "
        "розбиття вхідних або вихідних даних об'єкта тестування на класи еквівалентності, "
        "які система обробляє однаковим чином; для покриття обирається "
        "щонайменше одне представницьке значення з кожного валідного та невалідного класу."
    ),
    "boundary-value-analysis": (
        "Граничні значення: "
        "вибір тестових значень на межах впорядкованих класів еквівалентності та безпосередньо "
        "поруч із ними для виявлення граничних дефектів."
    ),
    "decision-table": (
        "Таблиці рішень: "
        "табличне подання комбінацій вхідних логічних умов (правил) та відповідних дій системи, "
        "що забезпечує систематичну перевірку складних бізнес-правил і логічних залежностей."
    ),
    "state-transition": (
        "Переходи станів: "
        "проєктування тестів на основі моделі скінченних станів шляхом перевірки допустимих "
        "і недопустимих переходів між станами під дією подій-тригерів із заданими умовами та результатами."
    ),
    "syntax-testing": (
        "Синтаксичне тестування: "
        "техніка проєктування тестів на основі формальної граматики, "
        "що передбачає генерацію як валідних вхідних даних, так і "
        "невалідних рядків із порушенням синтаксичних правил для перевірки парсерів та валідаторів."
    ),
    "use-case": (
        "Сценарії використання: "
        "проєктування тест-кейсів на основі сценаріїв взаємодії акторів із системою, "
        "що охоплюють основні дії, альтернативні гілки та обробку винятків."
    ),
}

ALIASES: dict[str, str] = {
    "equivalence-partitioning": "equivalence-partitioning",
    "ep": "equivalence-partitioning",
    "класи-еквівалентності": "equivalence-partitioning",
    "еквівалентне-розбиття": "equivalence-partitioning",
    "boundary-value-analysis": "boundary-value-analysis",
    "bva": "boundary-value-analysis",
    "граничні-значення": "boundary-value-analysis",
    "аналіз-граничних-значень": "boundary-value-analysis",
    "syntax-testing": "syntax-testing",
    "syntax": "syntax-testing",
    "синтаксичне-тестування": "syntax-testing",
    "синтаксис-тестинг": "syntax-testing",
    "decision-table": "decision-table",
    "decision-table-testing": "decision-table",
    "таблиці-рішень": "decision-table",
    "таблиця-рішень": "decision-table",
    "state-transition": "state-transition",
    "state-transition-testing": "state-transition",
    "переходи-станів": "state-transition",
    "use-case": "use-case",
    "use-case-testing": "use-case",
    "scenario-testing": "use-case",
    "сценарії-використання": "use-case",
}

NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Зводить різні варіанти написання техніки до єдиного ключа словника."""
    cleaned = name.strip().lower().replace("_", "-")
    cleaned = "-".join(cleaned.split())
    return ALIASES.get(cleaned, cleaned)


def lookup_test_technique(name: str) -> str:
    """Return verified information about one software test design technique.

    Use it when the user asks about a specific test design technique such as
    equivalence partitioning, boundary value analysis, syntax testing,
    decision table, state transition or use case testing.

    Args:
        name: identifier or name of the test design technique (in English or Ukrainian),
            for example "boundary-value-analysis", "bva", "syntax-testing", or "таблиці рішень".

    Returns:
        "<id>: <description>" or a line starting with NOT_FOUND.
    """

    key = normalize_name(name)
    if key not in TEST_TECHNIQUES:
        return f"{NOT_FOUND}: no verified information about '{name}'."
    return f"{key}: {TEST_TECHNIQUES[key]}"


def list_test_techniques() -> str:
    """Return identifiers of all test design techniques known to the environment."""
    return ", ".join(sorted(TEST_TECHNIQUES))
