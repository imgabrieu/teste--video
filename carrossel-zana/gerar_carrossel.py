import os, subprocess, html
IMG = "/tmp/claude-0/-home-user-teste--video/0d718929-1874-5c84-8a73-e298c8ceb965/images"
PUB = "/home/user/teste--video/my-video/public"
OUT = "/home/user/teste--video/carrossel-zana"
HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "."
N = 9
CSS = f"""
@font-face{{font-family:Poppins;font-weight:500;src:url(file://{PUB}/fonts/poppins-latin-500-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:600;src:url(file://{PUB}/fonts/poppins-latin-600-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:700;src:url(file://{PUB}/fonts/poppins-latin-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden;font-family:Poppins,sans-serif;color:#fff;background:#0A0A0A}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.photo{{position:absolute;inset:0;background-size:cover;background-position:center}}
.shade{{position:absolute;inset:0}}
.tag{{font-weight:600;font-size:24px;letter-spacing:.2em;text-transform:uppercase;color:#D6D6D6}}
.pos{{position:absolute;left:84px;right:84px}}
.logo{{position:absolute;right:72px;top:66px;width:170px}}
.count{{position:absolute;left:84px;top:72px;font-weight:600;font-size:24px;letter-spacing:.14em;color:#D6D6D6}}
.swipe{{position:absolute;right:84px;bottom:76px;font-weight:600;font-size:26px;letter-spacing:.1em;color:#fff}}
.num{{font-weight:700;font-size:150px;line-height:1;color:rgba(255,255,255,.22);letter-spacing:-.04em}}
h1{{font-weight:700;letter-spacing:-.03em;line-height:1.04}}
p{{font-weight:500;line-height:1.35}}
.rule{{width:84px;height:6px;background:#fff;border-radius:3px}}
"""
def page(body, bg="#0A0A0A"):
    return f"<!doctype html><meta charset=utf-8><style>{CSS} html,body{{background:{bg}}}</style><div class=s>{body}</div>"

def photo(n, grad):
    return f'<div class=photo style="background-image:url(file://{IMG}/{n}.jpg)"></div><div class=shade style="background:{grad}"></div>'

BOTTOM = "linear-gradient(to top,rgba(0,0,0,.88) 0%,rgba(0,0,0,.62) 34%,rgba(0,0,0,0) 66%),linear-gradient(to bottom,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%)"
def crit(i, n, num, title, q, sub):
    return page(photo(n, BOTTOM) + f'''
<div class=count>{i:02d} / {N:02d}</div>
<img class=logo src="file://{PUB}/logo/zana-white.png">
<div class=pos style="bottom:150px">
  <div class=tag style="margin-bottom:22px"><span style="color:#fff">{num}</span> &nbsp;—&nbsp; A foto não mostra</div>
  <h1 style="font-size:104px;margin:0 0 26px">{title}</h1>
  <p style="font-size:44px;color:#fff;max-width:880px">{q}</p>
  <p style="font-size:32px;color:#D6D6D6;margin-top:18px;max-width:860px">{sub}</p>
</div>
<div class=swipe>→</div>''')

slides = []
# 1 capa
slides.append(page(photo(4, "linear-gradient(to bottom,rgba(0,0,0,.72) 0%,rgba(0,0,0,.25) 34%,rgba(0,0,0,0) 52%),linear-gradient(to top,rgba(0,0,0,.85) 0%,rgba(0,0,0,0) 38%)") + f'''
<img class=logo src="file://{PUB}/logo/zana-white.png">
<div class=pos style="top:210px"><h1 style="font-size:98px">Uma casa pode impressionar em segundos.</h1></div>
<div class=pos style="bottom:140px"><div class=rule style="margin-bottom:30px"></div><p style="font-size:46px;font-weight:600;max-width:860px">Mas será que faz sentido daqui a 10 anos?</p></div>
<div class=swipe style="bottom:60px">DESLIZE →</div>'''))
# 2 a foto mostra
slides.append(page(photo(8, "linear-gradient(to top,rgba(0,0,0,.85) 0%,rgba(0,0,0,.5) 30%,rgba(0,0,0,0) 60%),linear-gradient(to bottom,rgba(0,0,0,.4) 0%,rgba(0,0,0,0) 20%)") + f'''
<div class=count>02 / {N:02d}</div>
<img class=logo src="file://{PUB}/logo/zana-white.png">
<div class=pos style="bottom:150px"><div class=tag style="margin-bottom:18px">A foto mostra</div>
<h1 style="font-size:96px">Pé-direito alto, tijolo aparente, luz aconchegante.</h1>
<p style="font-size:38px;color:#D6D6D6;margin-top:24px">E isso encanta. Mas é só o começo.</p></div>
<div class=swipe>→</div>'''))
# 3 transição (preto)
slides.append(page(f'''
<div class=count>03 / {N:02d}</div>
<div class=pos style="top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
  <div class=rule style="margin-bottom:44px"></div>
  <h1 style="font-size:122px">O que a foto <span style="color:#8C8C8C">não mostra</span> decide a sua rotina.</h1>
  <p style="font-size:38px;color:#D6D6D6;margin-top:44px">4 perguntas para fazer antes de se apaixonar.</p>
</div><div class=swipe>→</div>'''))
slides.append(crit(4, 9, "01", "Ruído", "Como é o barulho da rua e da vizinhança?", "Visite em horário de pico e à noite, não só num sábado de manhã."))
slides.append(crit(5, 10, "02", "Sol da tarde", "Como a luz entra na casa às 15h?", "A sala que brilha numa foto pode esquentar demais no verão."))
slides.append(crit(6, 11, "03", "Circulação", "Os ambientes conversam entre si?", "Receber, cozinhar e circular com a casa cheia precisa ser natural."))
slides.append(crit(7, 18, "04", "Daqui a 10 anos", "A casa acompanha a sua vida e o mercado?", "Localização, projeto e manutenção definem o quanto ela valoriza."))
# 8 afirmação (cinza claro)
slides.append(page(f'''
<div class=count style="color:#3A3A3A">08 / {N:02d}</div>
<div class=pos style="top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:#0A0A0A">
  <div class=rule style="margin-bottom:44px;background:#0A0A0A"></div>
  <h1 style="font-size:118px">Bonita, todo mundo vê.</h1>
  <h1 style="font-size:118px;color:#8C8C8C;margin-top:18px">Certa para você, a gente analisa.</h1>
</div><div class=swipe style="color:#0A0A0A">→</div>''', bg="#F2F2F2").replace("color:#fff;background:#0A0A0A","color:#fff"))
# 9 logo
slides.append(page(f'''
<div class=pos style="top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#0A0A0A">
  <img src="file://{PUB}/logo/zana-black.png" style="width:640px">
  <div class=rule style="margin:70px 0 40px;background:#0A0A0A"></div>
  <p style="font-size:44px;font-weight:600;color:#0A0A0A;max-width:820px">Escolhas que vão além da chave.</p>
  <p style="font-size:32px;color:#3A3A3A;margin-top:20px">Fale com a Zana Homes.</p>
</div>''', bg="#FFFFFF"))

for i, h in enumerate(slides, 1):
    p = os.path.join("/tmp/claude-0/s/234162692923/scratchpad/car", f"s{i}.html")
    open(p, "w").write(h)
    subprocess.run(["/opt/pw-browsers/chromium-1243/chrome-linux64/chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",
        "--force-device-scale-factor=1","--window-size=1080,1350","--virtual-time-budget=4000",f"--screenshot={OUT}/zana_carrossel_{i:02d}.png",f"file://{p}"],check=True,capture_output=True)
