import os, subprocess, html
IMG = "/tmp/claude-0/-home-user-teste--video/0d718929-1874-5c84-8a73-e298c8ceb965/images"
PUB = "/home/user/teste--video/my-video/public"
OUT = "/home/user/teste--video/carrossel-vendido"
HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "."
N = 13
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

BOTTOM = "linear-gradient(to top,rgba(0,0,0,.88) 0%,rgba(0,0,0,.62) 34%,rgba(0,0,0,0) 66%),linear-gradient(to bottom,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%)"

# ====== DADOS DO IMÓVEL (edite e rode de novo) ======
METRAGEM = "000 m²"
VAGAS = "0 vagas"
VALOR = "R$ 0,0 mi"
# =====================================================

BOTTOM = "linear-gradient(to top,rgba(0,0,0,.9) 0%,rgba(0,0,0,.62) 32%,rgba(0,0,0,0) 64%),linear-gradient(to bottom,rgba(0,0,0,.45) 0%,rgba(0,0,0,0) 22%)"
def room(i, n, label, title, sub):
    return page(photo(n, BOTTOM) + f'''
<div class=count>{i:02d} / {N:02d}</div>
<img class=logo src="file://{PUB}/logo/zana-white.png">
<div class=pos style="bottom:150px">
  <div class=tag style="margin-bottom:22px"><span style="color:#fff">{label}</span> &nbsp;—&nbsp; Vendido</div>
  <h1 style="font-size:112px;margin:0 0 24px">{title}</h1>
  <p style="font-size:40px;color:#D6D6D6;max-width:860px">{sub}</p>
</div>
<div class=swipe>→</div>''')

slides = []
# 1 capa
slides.append(page(photo(4, "linear-gradient(to bottom,rgba(0,0,0,.78) 0%,rgba(0,0,0,.3) 34%,rgba(0,0,0,0) 52%),linear-gradient(to top,rgba(0,0,0,.9) 0%,rgba(0,0,0,.45) 28%,rgba(0,0,0,0) 48%)") + f'''
<img class=logo src="file://{PUB}/logo/zana-white.png">
<div class=pos style="top:190px"><div style="display:inline-block;background:#fff;color:#0A0A0A;font-weight:700;font-size:30px;letter-spacing:.22em;padding:12px 30px;border-radius:999px;margin-bottom:34px">VENDIDO</div><h1 style="font-size:104px">Mais uma casa<br>que encontrou<br>o seu dono.</h1></div>
<div class=pos style="bottom:150px"><p style="font-size:40px;color:#D6D6D6;max-width:860px">Veja por dentro uma das casas que passaram pela Zana Homes.</p></div>
<div class=swipe style="bottom:76px">DESLIZE →</div>'''))
slides.append(room(2, 8, "Sala", "Sala", "Pé-direito alto e parede de tijolo aparente."))
slides.append(room(3, 10, "Sala", "Luz natural", "Janelas altas que deixam o dia entrar."))
slides.append(room(4, 11, "Cozinha", "Cozinha gourmet", "Bancada, coifa e integração com a área externa."))
slides.append(room(5, 12, "Jantar", "Jantar", "Mesa para receber, com painel ripado de madeira."))
slides.append(room(6, 13, "Varanda", "Varanda coberta", "Teto de madeira e palha, integrada à cozinha."))
slides.append(room(7, 14, "Piscina", "Piscina", "Revestida em pastilhas, no coração do pátio."))
slides.append(room(8, 18, "Pátio", "Pátio ao entardecer", "Deck, espreguiçadeiras e iluminação que valoriza."))
slides.append(room(9, 15, "Suíte", "Suíte", "Banheira com janela para o jardim."))
slides.append(room(10, 19, "Closet", "Closet", "Nichos, gavetas e sapateira planejados."))
slides.append(room(11, 16, "Quarto", "Quarto", "Piso amadeirado e iluminação embutida."))
# 12 texto
slides.append(page(f'''
<div class=count>12 / {N:02d}</div>
<div class=pos style="top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
  <div class=tag style="margin-bottom:34px">Retrofit</div>
  <div class=rule style="margin-bottom:44px"></div>
  <h1 style="font-size:112px">E se o seu imóvel ganhasse uma nova vida?</h1>
  <p style="font-size:40px;color:#D6D6D6;margin-top:44px;max-width:860px">Retrofit é modernizar, valorizar e dar novo propósito ao que já existe.</p>
</div><div class=swipe>→</div>'''))
# logo (último)
slides.append(page(f'''
<div class=pos style="top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#0A0A0A">
  <img src="file://{PUB}/logo/zana-black.png" style="width:640px">
  <div class=rule style="margin:70px 0 40px;background:#0A0A0A"></div>
  <p style="font-size:44px;font-weight:600;color:#0A0A0A;max-width:820px">Procurando um imóvel assim? Quer vender ou renovar o seu?</p>
  <p style="font-size:34px;color:#3A3A3A;margin-top:22px">Fale com a Zana Homes.</p>
</div>''', bg="#FFFFFF"))
for i, h in enumerate(slides, 1):
    p = os.path.join("/tmp/claude-0/s/234162692923/scratchpad/car", f"s{i}.html")
    open(p, "w").write(h)
    subprocess.run(["/opt/pw-browsers/chromium-1243/chrome-linux64/chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",
        "--force-device-scale-factor=1","--window-size=1080,1350","--virtual-time-budget=4000",f"--screenshot={OUT}/vendido_{i:02d}.png",f"file://{p}"],check=True,capture_output=True)
