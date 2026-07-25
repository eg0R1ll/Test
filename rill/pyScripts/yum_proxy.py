import os
import random
import sys

# Пути к файлам
PROXY_FILE = "proxy-list.txt"
YUM_CONF_FILE = "/etc/yum.conf"

def set_yum_proxy():
    # 1. Проверяем наличие файла со списком прокси
    if not os.path.exists(PROXY_FILE):
        print(f"Ошибка: Файл {PROXY_FILE} не найден.")
        sys.exit(1)

    # 2. Читаем все строки и выбираем случайную
    with open(PROXY_FILE, "r", encoding="utf-8") as f:
        proxies = [line.strip() for line in f if line.strip()]
        
    if not proxies:
        print(f"Ошибка: Файл {PROXY_FILE} empty.")
        sys.exit(1)

    random_proxy = random.choice(proxies)
    print(f"Выбран прокси: {random_proxy}")

    # 3. Читаем текущий yum.conf, чтобы обновить или добавить прокси
    try:
        with open(YUM_CONF_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except PermissionError:
        print(f"Ошибка доступа: Запустите скрипт через sudo (sudo python3 {sys.argv[0]})")
        sys.exit(1)

    # 4. Фильтруем старые настройки прокси, если они были
    new_lines = [line for line in lines if not line.strip().startswith("proxy=")]

    # 5. Добавляем новую строку прокси в конец секции [main] или в конец файла
    # Формат для CentOS: proxy=http://ip:port
    proxy_line = f"proxy=http://{random_proxy}\n"
    new_lines.append(proxy_line)

    # 6. Записываем обновленные настройки обратно в /etc/yum.conf
    try:
        with open(YUM_CONF_FILE, "w", encoding="utf-8") as f:
            f.writelines(new_lines)
        print(f"Настройки успешно записаны в {YUM_CONF_FILE}")
    except PermissionError:
        print(f"Ошибка доступа: Запустите скрипт через sudo (sudo python3 {sys.argv[0]})")
        sys.exit(1)

if __name__ == "__main__":
    set_yum_proxy()
