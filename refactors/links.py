import datetime
from datetime import date
from bs4 import BeautifulSoup


# Выделил извлечение даты из href в отдельную функцию
def extract_date_from_href(href: str) -> date | None:
    try:
        # TODO: Заменить на regex
        date_str: str = href.split("oil_xls_")[1][:8]
        target_date: date = datetime.datetime.strptime(date_str, "%Y%m%d").date()
        return target_date
    except Exception as e:
        # TODO: Заменить на logger
        print(f"Не удалось извлечь дату из ссылки {href}: {e}")


# Выдели проверку валидности href по заданному шаблону
def is_valid_link(href: str, pattern: str) -> bool:
    return pattern in href and href.endswith(".xls")


def parse_page_links(
    html: str,
    start_date: date,
    end_date: date,
    link_pattern: str = "/upload/reports/oil_xls/oil_xls_",
    base_url: str = "https://spimex.com",
) -> list:
    """
    Парсит ссылки на бюллетени с одной страницы:
    <a class="accordeon-inner__item-title link xls" href="/upload/reports/oil_xls/oil_xls_20240101_test.xls">link1</a>
    """

    results = []
    soup = BeautifulSoup(html, "html.parser")
    links = soup.find_all("a", class_="accordeon-inner__item-title link xls")
    for link in links:
        href = link.get("href")
        if not href:
            continue

        # Убираем query параметры из href
        href = href.split("?")[0]

        # Проверяем что нужный нам паттерн есть в href
        if not is_valid_link(href, link_pattern):
            continue

        # Получаем дату из href
        file_date: date | None = extract_date_from_href(href)

        if file_date is None:
            continue

        # Проверяем диапазон полученной даты
        if start_date <= file_date <= end_date:
            u = href if href.startswith("http") else f"{base_url}{href}"
            results.append((u, file_date))
        else:
            print(f"Ссылка {href} вне диапазона дат")
    return results
