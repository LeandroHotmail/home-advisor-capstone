import sys,re
d=sys.argv[1]
p=open(d+'/ppt/presentation.xml').read(); r=open(d+'/ppt/_rels/presentation.xml.rels').read()
rid={m.group(1):m.group(2) for m in re.finditer(r'Id="(rId\d+)"[^>]*Target="(slides/[^"]+)"',r)}
rid.update({m.group(2):m.group(1) for m in re.finditer(r'Target="(slides/[^"]+)"[^>]*Id="(rId\d+)"',r)})
for i,m in enumerate(re.findall(r'<p:sldId [^>]*r:id="(rId\d+)"',p),1): print(i,rid.get(m))
