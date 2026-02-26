import sys
import pathlib


def load(path: str | pathlib.Path) -> list:
    """Loads the file and reads it line by line."""
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.readlines()
    except FileNotFoundError:
        print(f'File {path} not found!') 
        sys.exit(1)
    except Exception as e:
        print(f'Unexpected error: {e}')
        sys.exit(1)


def parse_line(line: str) -> dict | None:
    """Parses a single log line. Expecting format: Date Time LEVEL Message."""
    parts = line.strip().split(' ', 3)
    valid_lvl = {'INFO', 'DEBUG', 'WARNING', 'ERROR'}

    if len(parts) < 4 or parts[2] not in valid_lvl:
        return None  # invalid  format
    
    return {
        'date': parts[0],
        'time': parts[1],
        'lvl': parts[2],
        'message': parts[3],
    }


def count(log_lines: list) -> dict:
    """Counts the amount of occurrences for each level."""
    counted = {'INFO': 0, 'DEBUG': 0, 'WARNING': 0, 'ERROR': 0}

    for l in log_lines:
        parsed = parse_line(l)
        if parsed and parsed['lvl'] in counted:
            counted[parsed['lvl']] += 1
    return counted


def lvl_filter(log_lines: list, lvl: str) -> list:
    """Filters logs by level."""
    if not lvl:
        return []
    
    return [i for i in log_lines if (parsed := parse_line(i)) and parsed['lvl'] == lvl] 


def out(counted: dict, filtered: list, lvl: str = None) -> None:
    """Outputs the statistics and filtered logs to the console."""
    print(f"{'Level':<10} | {'Count':<5}")
    print('-' * 18)
    
    for k, v in counted.items():
        print(f'{str(k):<10} | {str(v):<5}')

    if lvl and filtered:
        print(f"\nDetails for level '{lvl}':")
        for i in filtered:
            print(i.strip())
    elif lvl and not filtered:
        print(f"\nNo records found for level '{lvl}'.")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <path> [log_level]')
        sys.exit(1)

    p = pathlib.Path(sys.argv[1])
    lvl = sys.argv[2].upper() if len(sys.argv) > 2 else None

    log_lines = load(p)
    
    if not log_lines or not parse_line(log_lines[0]):
        print('The file is empty or has an invalid format!')
        sys.exit(1)

    c = count(log_lines)
    f = lvl_filter(log_lines, lvl)
    out(c, f, lvl)