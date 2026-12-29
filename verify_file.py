import re

with open(r'C:\Users\Nathans first comput\knox\content\business.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

bonus_start_idx = None
for i, line in enumerate(lines):
    if 'data-hermes-send' in line:
        bonus_start_idx = i
        break

print(f'data-hermes-send first found at line index {bonus_start_idx} (line number {bonus_start_idx+1})')
[print(f'{j+1}|{line.rstrip()}') for j in range(bonus_start_idx, min(bonus_start_idx+10, len(lines)))]
