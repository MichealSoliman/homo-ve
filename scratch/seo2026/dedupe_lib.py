import re
def element(x, i, tag):
    d = 0
    for m in re.finditer(rf'<(/?){tag}\b', x[i:]):
        d += -1 if m[1] else 1
        if d == 0: return i + x.index('>', i + m.start()) + 1 - i
