import copy, os, re
from lxml import etree

NS = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
A = '{%s}' % NS['a']


class Slide:
    def __init__(self, root, name):
        self.root, self.name = root, name
        self.path = os.path.join(root, 'ppt/slides', name)
        self.tree = etree.parse(self.path)

    def shape(self, sid):
        for c in self.tree.iter('{%s}cNvPr' % NS['p']):
            if c.get('id') == str(sid):
                return c.getparent().getparent()
        raise KeyError(sid)

    def text(self, sid, paras):
        set_paras(self.shape(sid).find('p:txBody', NS), paras)

    def move(self, sid, x=None, y=None, cx=None, cy=None):
        sp = self.shape(sid)
        off = sp.find('./p:spPr/a:xfrm/a:off', NS)
        ext = sp.find('./p:spPr/a:xfrm/a:ext', NS)
        if x is not None: off.set('x', str(x))
        if y is not None: off.set('y', str(y))
        if cx is not None: ext.set('cx', str(cx))
        if cy is not None: ext.set('cy', str(cy))

    def delete(self, sid):
        sp = self.shape(sid)
        sp.getparent().remove(sp)

    def notes(self, text):
        rels = os.path.join(self.root, 'ppt/slides/_rels', self.name + '.rels')
        r = open(rels).read()
        m = re.search(r'Target="\.\./notesSlides/([^"]+)"', r)
        if not m:
            return False
        np_ = os.path.join(self.root, 'ppt/notesSlides', m.group(1))
        t = etree.parse(np_)
        for sp in t.iter('{%s}sp' % NS['p']):
            ph = sp.find('.//p:nvPr/p:ph', NS)
            if ph is not None and ph.get('type') == 'body':
                set_paras(sp.find('p:txBody', NS), text.split('\n'))
                t.write(np_, xml_declaration=True, encoding='UTF-8', standalone=True)
                return True
        return False

    def save(self):
        self.tree.write(self.path, xml_declaration=True, encoding='UTF-8', standalone=True)


def set_paras(body, paras):
    old = body.findall('a:p', NS)
    if not old:
        old = [etree.SubElement(body, A + 'p')]
    tmpl = [copy.deepcopy(p) for p in old]
    for p in old:
        body.remove(p)
    for i, spec in enumerate(paras):
        t = copy.deepcopy(tmpl[min(i, len(tmpl) - 1)])
        runs = t.findall('a:r', NS)
        bold_r = next((r for r in runs if r.find('a:rPr', NS) is not None and r.find('a:rPr', NS).get('b') == '1'), None)
        norm_r = next((r for r in runs if r.find('a:rPr', NS) is None or r.find('a:rPr', NS).get('b') != '1'), None)
        base = runs[0] if runs else None
        for r in t.findall('a:r', NS) + t.findall('a:br', NS) + t.findall('a:fld', NS):
            t.remove(r)
        if isinstance(spec, str):
            spec = [(spec, None)]
        end = t.find('a:endParaRPr', NS)
        for txt, bold in spec:
            if bold is True:
                src = bold_r if bold_r is not None else base
            elif bold is False:
                src = norm_r if norm_r is not None else base
            else:
                src = base
            if src is None:
                r = etree.Element(A + 'r'); etree.SubElement(r, A + 't')
            else:
                r = copy.deepcopy(src)
            rpr = r.find('a:rPr', NS)
            if bold is not None and rpr is not None:
                rpr.set('b', '1' if bold else '0')
            r.find('a:t', NS).text = txt
            if txt != txt.strip():
                r.find('a:t', NS).set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
            if end is not None:
                end.addprevious(r)
            else:
                t.append(r)
        body.append(t)
