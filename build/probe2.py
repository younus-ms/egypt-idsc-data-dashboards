import subprocess, re
APP = '.'
html = open(APP, encoding='utf-8').read()
probe = """<script>
document.addEventListener('DOMContentLoaded', function(){
  setTimeout(function(){
    SCREEN='an'; render();
    setTimeout(function(){
      const cw = document.documentElement.clientWidth;
      const bad = [];
      document.querySelectorAll('*').forEach(e=>{
        const r = e.getBoundingClientRect();
        if(r.left < -1 || r.right > cw + 1) bad.push(e.tagName+'.'+String(e.className).slice(0,40)+' L='+Math.round(r.left)+' R='+Math.round(r.right)+' W='+Math.round(r.width));
      });
      const d=document.createElement('div'); d.id='PROBE'; d.textContent='PROBE::'+JSON.stringify({cw:cw, sw:document.documentElement.scrollWidth, bad:bad.slice(0,10)});
      document.body.appendChild(d);
    }, 500);
  }, 100);
});
</script>"""
open('.','w',encoding='utf-8').write(html.replace('</body>', probe+'\n</body>'))
p = subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--disable-dev-shm-usage',
                    '--window-size=1400,1200','--virtual-time-budget=15000','--dump-dom',
                    'file://.'], capture_output=True, text=True, timeout=100)
m = re.search(r'PROBE::(\{.*?\})</div>', p.stdout, re.S)
print(m.group(1) if m else 'no probe')
