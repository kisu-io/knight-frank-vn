#!/usr/bin/env python3
"""
telegram-ascii-table: Create formatted ASCII tables for Telegram (plain text, no colors)
Usage: echo '{"headers":["A","B"],"rows":[[1,2],[3,4]]}' | telegram-ascii-table
"""

import json
import sys
import re

def strip_ansi(text):
    """Remove ANSI color codes"""
    ansi = re.compile(r'\x1b\[[0-9;]*m')
    return ansi.sub('', text)

def create_plain_table(headers, rows, title=''):
    """Create plain ASCII table without colors"""
    # Calculate column widths
    widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            if i < len(widths):
                widths[i] = max(widths[i], len(str(cell)))
    
    # Pad to even widths for better mobile display
    widths = [max(w, 8) for w in widths]
    
    sep = '+' + '+'.join('-' * (w + 2) for w in widths) + '+'
    header_line = '|' + '|'.join(' %s ' % str(h).center(widths[i]) for i, h in enumerate(headers)) + '|'
    
    result = []
    if title:
        result.append(title)
    result.append(sep)
    result.append(header_line)
    result.append(sep)
    for row in rows:
        # Ensure row has same length as headers
        padded_row = list(row) + [''] * (len(headers) - len(row))
        row_line = '|' + '|'.join(' %s ' % str(cell).ljust(widths[i]) for i, cell in enumerate(padded_row[:len(headers)])) + '|'
        result.append(row_line)
    result.append(sep)
    
    return '\n'.join(result)

def main():
    mobile = '--mobile' in sys.argv
    
    # Read from stdin or argument
    if len(sys.argv) > 1 and sys.argv[1] not in ('--mobile',):
        raw = sys.argv[1]
    else:
        raw = sys.stdin.read().strip()
    
    if not raw:
        print("No data provided")
        return
    
    data = json.loads(raw)
    
    # Key-value format
    if 'data' in data:
        items = data['data']
        title = data.get('title', '')
        if isinstance(items, dict):
            headers = ['Key', 'Value']
            rows = [[str(k), str(v)] for k, v in items.items()]
        else:
            headers = ['Key', 'Value']
            rows = [[str(a), str(b)] for a, b in items]
        result = create_plain_table(headers, rows, title)
    else:
        headers = data.get('headers', [])
        rows = data.get('rows', [])
        title = data.get('title', '')
        result = create_plain_table(headers, rows, title)
    
    print(result)

if __name__ == '__main__':
    main()
