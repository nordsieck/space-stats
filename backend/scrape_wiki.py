from dataclasses import dataclass
from enum import Enum
import bs4
import typing
import re
import wikipedia
import pandas as pd


class Status(Enum):
    OPEN = 1
    CLOSED = 2


pages = [
    ["List of Falcon 9 and Falcon Heavy launches (2010-2019)", Status.CLOSED],
]

urls = [
    [
        "https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches_(2010%E2%80%932019)",
        Status.CLOSED,
    ],
]


@dataclass
class Launch:
    num: int


type Column = str or typing.List[Column]


def get_page(page: str) -> str:
    w = wikipedia.page(page)
    text = w.html().encode("UTF-8")

    parse_page(text)

    # soup = bs4.BeautifulSoup(text, 'html.parser')

    # print(soup)

    # r = requests.get(page)

    # soup = bs4.BeautifulSoup(r.text, 'html.parser')
    # tag = soup.find("meta", property="mw:PageProp/toc")

    # tables = tag.find_all("table")

    # process_table(tables[0])

    return ""


def parse_page(text: str) -> str:
    try:
        df = pd.read_html(text)
    except Exception as e:
        print(e)

    first = df[0]
    f = first[first["Flight No."] == 1]

    print(f)

    columns = list(f.columns)

    print(columns)

    return ""


def process_table(tag: bs4.Tag):
    tbody = tag.find("tbody")
    rows = tbody.find_all("tr")

    header = rows[0]
    rows = rows[1:]

    contents = []
    while len(rows) > 0:
        width = rows[0].find("th")["rowspan"]
        width = int(width)
        contents.append(rows[:width])
        rows = rows[width:]

    print(contents[3])

    process_description(contents[0][1])


def process_raw_data(tags: typing.List[bs4.Tag]) -> typing.List[Column]:
    for tag in tags:
        if isinstance(tag, bs4.NavigableString):
            continue
        if tag.br is not None:
            tag.br.insert_after(" ")

    result = [t.get_text().strip() for t in tags]
    result = [remove_annotations(r) for r in result if r != ""]
    result = [r.replace("\xa0", " ") for r in result]
    result = [r.replace("\u2011", "-") for r in result]

    return result


def process_data(tags: typing.List[bs4.Tag]) -> typing.List[Column]:
    raw_data = process_raw_data(tags)

    return [
        raw_data[0],
        raw_data[1],
        [[raw_data[2], raw_data[9]]],
        [
            [
                raw_data[3],
                raw_data[4],
                raw_data[5],
                raw_data[6],
                raw_data[7],
                raw_data[8],
            ]
        ],
    ]


def process_description(tag: bs4.Tag) -> str:
    text = tag.get_text()
    tokens = re.split(r"\[\d\]", text)
    return "".join(tokens)


def process_header(tag: bs4.Tag) -> typing.List[str]:
    columns = tag.find_all("th")

    for column in columns:
        if isinstance(column, bs4.NavigableString):
            continue
        if column.br is not None:
            column.br.insert_after(" ")

    return [remove_annotations(c.get_text().strip()) for c in columns]


def remove_annotations(s: str) -> str:
    pattern = re.compile(r"^([^[]+)(\[[0-9a-zA-Z]+\])*$")

    m = re.match(pattern, s)
    return m.groups()[0]
