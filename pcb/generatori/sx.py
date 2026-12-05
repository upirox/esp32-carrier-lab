"""Minimal S-expression reader/writer for KiCad files."""
import re, math, uuid as _uuid


class Q(str):
    """Quoted string atom."""


_tok = re.compile(r'\s*(\(|\)|"(?:\\.|[^"\\])*"|[^\s()"]+)')


def parse(text):
    pos, stack, cur = 0, [], []
    root = cur
    for m in _tok.finditer(text):
        t = m.group(1)
        if t == '(':
            new = []
            cur.append(new)
            stack.append(cur)
            cur = new
        elif t == ')':
            cur = stack.pop()
        elif t.startswith('"'):
            cur.append(Q(t[1:-1].replace('\\"', '"').replace('\\\\', '\\')))
        else:
            cur.append(t)
    return root[0]


def fmt_atom(a):
    if isinstance(a, Q):
        return '"' + a.replace('\\', '\\\\').replace('"', '\\"') + '"'
    if isinstance(a, float):
        s = ('%.4f' % a).rstrip('0').rstrip('.')
        return '0' if s in ('-0', '') else s
    return str(a)


def dump(x, ind=0):
    if not isinstance(x, list):
        return fmt_atom(x)
    simple = all(not isinstance(c, list) for c in x)
    if simple or len(dump_flat(x)) < 100:
        return dump_flat(x)
    out = '(' + ' '.join(fmt_atom(c) for c in x if not isinstance(c, list))
    # keep leading atoms, then children on new lines
    parts = []
    lead = True
    s = '('
    for c in x:
        if isinstance(c, list):
            lead = False
            parts.append('\n' + '  ' * (ind + 1) + dump(c, ind + 1))
        else:
            if lead:
                s += ('' if s == '(' else ' ') + fmt_atom(c)
            else:
                parts.append(' ' + fmt_atom(c))
    return s + ''.join(parts) + '\n' + '  ' * ind + ')'


def dump_flat(x):
    if not isinstance(x, list):
        return fmt_atom(x)
    return '(' + ' '.join(dump_flat(c) for c in x) + ')'


def find(x, key):
    for c in x:
        if isinstance(c, list) and c and c[0] == key:
            return c
    return None


def findall(x, key):
    return [c for c in x if isinstance(c, list) and c and c[0] == key]


def uid():
    return Q(str(_uuid.uuid4()))


def rot(x, y, a):
    """KiCad rotation (y down, positive angle = CCW on screen)."""
    r = math.radians(a)
    return x * math.cos(r) + y * math.sin(r), -x * math.sin(r) + y * math.cos(r)
