# proxy: https://proxyscrape.com/free-proxy-list (exported proxy format: ip:port)

import os
import random
import sys

# Пути к файлам
PROXY_FILE = "free-proxy-list.txt"
APT_CONF_FILE = "/etc/apt/apt.conf"

def set_apt_proxy():
    # 1. Проверяем наличие файла со списком прокси
    if not os.path.exists(PROXY_FILE):
        print(f"Ошибка: Файл {PROXY_FILE} не найден.")
        sys.exit(1)

    # 2. Читаем все строки и выбираем случайную
    with open(PROXY_FILE, "r", encoding="utf-8") as f:
        # Убираем пустые строки и пробелы
        proxies = [line.strip() for line in f if line.strip()]

    if not proxies:
        print(f"Ошибка: Файл {PROXY_FILE} пуст.")
        sys.exit(1)

    random_proxy = random.choice(proxies)
    print(f"Выбран прокси: {random_proxy}")

    # 3. Формируем содержимое для apt.conf
    # Формат: Acquire::http::Proxy "http://ip:port/";
    apt_config_content = (
        f'Acquire::http::Proxy "http://{random_proxy}/";\n'
        f'Acquire::https::Proxy "http://{random_proxy}/";\n'
    )

    # 4. Записываем настройки в /etc/apt/apt.conf
    try:
        with open(APT_CONF_FILE, "w", encoding="utf-8") as f:
            f.write(apt_config_content)
        print(f"Настройки успешно записаны в {APT_CONF_FILE}")
    except PermissionError:
        print(f"Ошибка доступа: Запустите скрипт через sudo (sudo python3 {sys.argv[0]})")
        sys.exit(1)


if __name__ == "__main__":
    set_apt_proxy()
