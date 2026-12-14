#!/usr/bin/env python3
from pathlib import Path
import re
p=Path(__file__).resolve().parents[1]/'game/generated/hawaii_xex'
s=(p/'mw2012_register.cpp').read_text()
t=(p/'mw2012_init.cpp').read_text()
a=re.findall(r'SetFunction\((0x\w+), (\w+)\);',s)
b=re.findall(r'\{ (0x\w+), (\w+) \}',t.split('{ 0, nullptr }')[0])
if not a or a!=b or s.count('SetFunction(')!=len(b) or '{ 0, nullptr }' not in t:
 raise SystemExit('DLL registration table differs from the generated calls')
print(f'All {len(a)} registration entries match by address, symbol and order.')
