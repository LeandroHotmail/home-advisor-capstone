import sys,re
from lxml import etree
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
t=etree.parse(sys.argv[1])
for sp in t.iter('{%s}sp'%ns['p'],'{%s}grpSp'%ns['p'],'{%s}cxnSp'%ns['p']):
    nm=sp.find('.//p:cNvPr',ns)
    off=sp.find('./p:spPr/a:xfrm/a:off',ns) if sp.tag.endswith('}sp') or sp.tag.endswith('cxnSp') else sp.find('./p:grpSpPr/a:xfrm/a:off',ns)
    ext=sp.find('./p:spPr/a:xfrm/a:ext',ns)
    txt=' / '.join(''.join(r.text or '' for r in p.iter('{%s}t'%ns['a'])) for p in sp.findall('./p:txBody/a:p',ns))
    print(sp.tag.split('}')[1], nm.get('id'), nm.get('name'), off.attrib if off is not None else '', ext.attrib if ext is not None else '', '|', txt[:90])
