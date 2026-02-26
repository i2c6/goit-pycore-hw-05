import re


def num_gen(text: str) -> list[float]:
    '''
    Extracts numbers from text and converts them to a list of floats
    Handles numbers using a both . and , as a separator (e.g: 12.34; 56,78)
    '''
    text = text.replace(',', '.')
    return list(map(float, re.findall('\d+\.\d+|\d+', text)))


def profit_sum(text: str, func: callable) -> float:
    '''Calculates the total sum using the provided generator function'''
    return sum(func(text))