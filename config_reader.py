import configparser
import os


def read_query_config():
    config_path = os.path.join(os.path.dirname(__file__), "config.ini")
    config = configparser.ConfigParser()

    if not config.read(config_path, encoding="utf-8"):
        raise FileNotFoundError(f"Не найден config.ini по пути: {config_path}")

    if not config.has_section("query"):
        raise RuntimeError("В config.ini нет раздела [query]")

    return config