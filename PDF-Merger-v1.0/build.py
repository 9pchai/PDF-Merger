import re,base64
N='node_modules/'
t=open('template.html',encoding='utf-8').read()
rd=lambda q:open(N+q,encoding='utf-8').read()
css=open(N+'@fontsource/kanit/400.css',encoding='utf-8').read()
rng={s:re.search(r'/\* kanit-%s-400-normal \*/.*?unicode-range:\s*([^;]+);'%s,css,re.S).group(1) for s in ('thai','latin')}
faces=[]
for w in (400,500,600,700):
    for s in ('thai','latin'):
        b=base64.b64encode(open(N+f'@fontsource/kanit/files/kanit-{s}-{w}-normal.woff2','rb').read()).decode()
        faces.append("@font-face{font-family:'Kanit';font-style:normal;font-weight:%d;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}"%(w,b,rng[s]))
out=(t.replace('/*FONTS*/','\n'.join(faces),1).replace('/*PDFLIB*/',rd('pdf-lib/dist/pdf-lib.min.js'),1)
 .replace('/*PDFJS*/',rd('pdfjs-dist/build/pdf.min.js'),1).replace('/*PDFWORKER*/',rd('pdfjs-dist/build/pdf.worker.min.js'),1))
import hashlib
def h(x): return "'sha256-"+base64.b64encode(hashlib.sha256(x.encode('utf-8')).digest()).decode()+"'"
scripts=re.findall(r'<script>(.*?)</script>',out,re.S)
styles=re.findall(r'<style>(.*?)</style>',out,re.S)
assert len(styles)==1
csp=("default-src 'none'; script-src "+' '.join(h(x) for x in scripts)+"; style-src "+h(styles[0])+
     "; font-src data:; img-src data: blob:; worker-src blob:; connect-src 'none'; form-action 'none'; base-uri 'none'; object-src 'none'; frame-src 'none'; media-src 'none'")
out=out.replace('/*CSP*/',csp,1)
open('PDF-Merger.html','w',encoding='utf-8').write(out)

