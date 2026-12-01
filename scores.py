"""Таблица рекордов: общая для всех игр, хранится в scores.json."""
import json
import os
import sys

def _data_dir():
    """Куда писать scores.json.

    Из исходников - рядом с проектом. В собранном приложении (PyInstaller) папка
    с программой временная или недоступна для записи, поэтому используем
    папку данных пользователя.
    """
    if not getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(__file__))
    if sys.platform == "win32":
        base = os.environ.get("APPDATA") or os.path.expanduser("~")
    else:
        base = os.environ.get("XDG_DATA_HOME") or os.path.join(
            os.path.expanduser("~"), ".local", "share"
        )
    folder = os.path.join(base, "GameBox")
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        return os.path.dirname(os.path.abspath(__file__))
    return folder


SCORES_FILE = os.path.join(_data_dir(), "scores.json")

# Игры, где результат тем лучше, чем он МЕНЬШЕ (попытки, время реакции)
LOWER_IS_BETTER = {"guess_number", "reaction"}


def _load():
    try:
        with open(SCORES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def _save(data):
    try:
        with open(SCORES_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError:
        pass  # не удалось сохранить - игра не должна из-за этого падать


def add(game, score):
    """Добавить результат игры (game - имя модуля, например 'snake')."""
    data = _load()
    data.setdefault(game, []).append(score)
    _save(data)


def best(game):
    """Лучший результат игры или None, если ещё не играли."""
    results = _load().get(game, [])
    if not results:
        return None
    return min(results) if game in LOWER_IS_BETTER else max(results)
