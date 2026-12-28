"""Reads an answer out of text and compares it with the right one."""
import re

from questions import CANNOT

NUMBER = r"-?\d+(?:\.\d+)?"
TIME = r"\d{1,2}:\d{2}"


def read(text: str):
    """The value, if the text is nothing but an answer in the format that was asked for."""
    text = text.strip(" \n\t*.").lower()
    if text == CANNOT:
        return CANNOT
    if re.fullmatch(TIME, text):
        return text.zfill(5)
    if re.fullmatch(NUMBER, text):
        return float(text)
    return None


def dig(text: str):
    """The last thing in the text that could be an answer, whatever is around it."""
    text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text.lower())     # 1,240 is 1240
    text = re.sub(r"(?<=\d),(?=\d{1,2}\b)", ".", text)          # 37,50 is 37.50
    found = re.findall(rf"{CANNOT}|\b{TIME}\b|(?<![\d.]){NUMBER}", text)
    return read(found[-1]) if found else None


def same(value, answer) -> bool:
    if isinstance(value, float) and not isinstance(answer, str):
        return abs(value - answer) < 0.005
    return value == answer
