"""Build the five-language static site. Run: python src/build.py (needs Pillow only when --images DIR is given)."""
import html,os,re,sys,json,shutil
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0,str(Path(__file__).parent))
import policy
from policy import MAIL
ROOT=Path(__file__).resolve().parent.parent
SITE='https://chouchoustudio.github.io'
LANGS=['zh','en','ja','ko','fr']
TAG=dict(zh='zh-Hant',en='en',ja='ja',ko='ko',fr='fr')
NAME=dict(zh='繁體中文',en='English',ja='日本語',ko='한국어',fr='Français')
DATE=dict(zh='2026 年 12 月 31 日',en='December 31, 2026',ja='2026年12月31日',ko='2026년 12월 31일',fr='31 décembre 2026')
PAGES=['home','privacy','terms','delete','support']
PATH=dict(home='',privacy='privacy/',terms='terms/',delete='delete-account/',support='support/')
UI={
'zh':dict(brand='便便小偷',privacy='隱私權政策',terms='使用條款',delete='刪除帳號與資料',support='聯絡客服',lang='語言',skip='跳到主要內容',updated='更新日期',toc='本頁內容',mail='寄信給客服',req='寄出刪除申請',subj='刪除便便小偷帳號',body='我想刪除這個 Google 帳號在便便小偷的雲端存檔與登入資料。',
 desc='上廁所也有薪水。計時、算出這趟偷了多少，收集小偷造型的手機小遊戲。',
 h1='上廁所，<br>也在領薪水。',lead='按下計時，辦完正事，看看這一趟從老闆那裡偷回多少。',status='Android 版準備中，尚未開放下載',
 rt='偷薪收據',pay='時薪',min='蹲了幾分鐘',unit='分鐘',got='這趟入袋',note='只供娛樂，請勿拿給老闆報帳。',cur='TWD',rate=200,
 s1='進去按一下，出來就有收據',caps=[('選大號或小號','首頁直接開始，今天偷了多少一眼看到。'),('放心蹲，錢會自己跳','計時的時候，金額跟著一秒一秒增加。'),('用偷薪幣換造型','做每日任務賺偷薪幣，換一身更可疑的打扮。')],
 s2='同一坨，換個身分再潛入',s2p='達成成就或用偷薪幣解鎖造型。',alts=['扛著錢袋的便便小偷','天使造型','棒球員造型','綠色魔術師造型','粉紅西裝造型'],
 s3='薪水多少，是你的秘密',s3p='薪資和如廁紀錄預設只存在你的手機裡，不登入也能完整遊玩。想換手機時，再自己決定要不要開啟 Google 雲端存檔。',s3a='看隱私權政策',shot='遊戲畫面：'),
'en':dict(brand='Poop Thief',privacy='Privacy policy',terms='Terms of use',delete='Delete account and data',support='Contact support',lang='Language',skip='Skip to main content',updated='Last updated',toc='On this page',mail='Email support',req='Email a deletion request',subj='Delete my Poop Thief account',body='Please delete the Poop Thief cloud save and sign-in data for this Google account.',
 desc='You get paid to poop. A mobile game that times each break, counts the loot and dresses up a tiny thief.',
 h1='You get paid<br>to poop.',lead='Start the timer, do your business, and see how much you stole back from the boss.',status='Android version in the works. Not available to download yet.',
 rt='Loot receipt',pay='Hourly pay',min='Minutes on the throne',unit='min',got='This trip’s loot',note='For entertainment only. Do not expense this.',cur='USD',rate=25,
 s1='Tap on the way in, get a receipt on the way out',caps=[('Pick poop or pee','Start from the home screen and see today’s loot at a glance.'),('Sit back, the money ticks up','The amount climbs every second while the timer runs.'),('Trade coins for outfits','Earn coins from daily tasks and buy a more suspicious look.')],
 s2='Same poop, new identity',s2p='Unlock outfits with achievements or coins.',alts=['Poop Thief carrying a money bag','Angel outfit','Baseball outfit','Green magician outfit','Pink suit outfit'],
 s3='Your salary is your secret',s3p='Pay and bathroom records stay on your phone by default, and you can play the full game without signing in. Google cloud save is there if you want it when you change phones.',s3a='Read the privacy policy',shot='Game screen: '),
'ja':dict(brand='Poop Thief',privacy='プライバシーポリシー',terms='利用規約',delete='アカウントとデータの削除',support='お問い合わせ',lang='言語',skip='本文へ移動',updated='最終更新日',toc='このページの内容',mail='メールを送る',req='削除依頼メールを送る',subj='Poop Thief アカウント削除',body='この Google アカウントの Poop Thief のクラウドセーブとログイン情報の削除を依頼します。',
 desc='トイレの時間も給料のうち。時間を計り、稼いだ額を数え、小さな泥棒を着せ替えるスマホゲーム。',
 h1='トイレ中も、<br>給料は出る。',lead='タイマーを押して、用を足して、会社からいくら取り返したか確かめよう。',status='Android 版は準備中です。まだダウンロードできません。',
 rt='給料泥棒レシート',pay='時給',min='こもった時間',unit='分',got='今回の稼ぎ',note='娯楽用です。経費では落ちません。',cur='JPY',rate=1500,
 s1='入るときに押す。出たらレシート',caps=[('大か小を選ぶ','ホーム画面からすぐ開始。今日の稼ぎもひと目でわかります。'),('座っているだけで増える','計測中は、金額が 1 秒ごとに増えていきます。'),('コインで着せ替え','毎日のミッションでコインを集めて、もっと怪しい姿に。')],
 s2='中身は同じ、変装は自由',s2p='衣装は実績やコインで手に入ります。',alts=['お金の袋をかついだ Poop Thief','天使の衣装','野球選手の衣装','緑の手品師の衣装','ピンクのスーツの衣装'],
 s3='給料の額は、あなただけの秘密',s3p='給料とトイレの記録は、既定では端末内だけに保存され、ログインなしですべて遊べます。機種変更のときは、必要に応じて Google クラウドセーブを使えます。',s3a='プライバシーポリシーを読む',shot='ゲーム画面：'),
'ko':dict(brand='Poop Thief',privacy='개인정보처리방침',terms='이용약관',delete='계정 및 데이터 삭제',support='고객 문의',lang='언어',skip='본문으로 이동',updated='최종 업데이트',toc='이 페이지의 내용',mail='이메일 보내기',req='삭제 요청 메일 보내기',subj='Poop Thief 계정 삭제',body='이 Google 계정의 Poop Thief 클라우드 저장 데이터와 로그인 정보를 삭제해 주세요.',
 desc='화장실에서도 월급은 쌓인다. 시간을 재고, 번 돈을 세고, 작은 도둑을 꾸미는 모바일 게임.',
 h1='화장실에서도<br>월급은 쌓인다.',lead='타이머를 누르고 볼일을 본 뒤, 사장님에게서 얼마나 되찾았는지 확인하세요.',status='Android 버전을 준비 중입니다. 아직 다운로드할 수 없습니다.',
 rt='월급 도둑 영수증',pay='시급',min='앉아 있던 시간',unit='분',got='이번 수입',note='재미로만 보세요. 사장님께 경비로 청구하지 마세요.',cur='KRW',rate=15000,
 s1='들어갈 때 누르면, 나올 때 영수증',caps=[('큰일 또는 작은일 선택','홈 화면에서 바로 시작하고 오늘 번 돈을 한눈에 확인하세요.'),('앉아만 있어도 올라가는 돈','시간을 재는 동안 금액이 매초 늘어납니다.'),('코인으로 의상 교환','오늘의 미션으로 코인을 모아 더 수상한 모습으로 변신하세요.')],
 s2='같은 똥, 새로운 신분',s2p='업적을 달성하거나 코인으로 의상을 얻으세요.',alts=['돈주머니를 멘 Poop Thief','천사 의상','야구 선수 의상','초록 마술사 의상','분홍 정장 의상'],
 s3='월급은 나만의 비밀',s3p='급여와 화장실 기록은 기본적으로 휴대폰에만 저장되며, 로그인하지 않아도 모두 즐길 수 있습니다. 휴대폰을 바꿀 때 원하면 Google 클라우드 저장을 켜세요.',s3a='개인정보처리방침 보기',shot='게임 화면: '),
'fr':dict(brand='Poop Thief',privacy='Politique de confidentialité',terms='Conditions d’utilisation',delete='Supprimer le compte et les données',support='Contacter l’assistance',lang='Langue',skip='Aller au contenu',updated='Dernière mise à jour',toc='Sur cette page',mail='Écrire à l’assistance',req='Envoyer la demande de suppression',subj='Supprimer mon compte Poop Thief',body='Merci de supprimer la sauvegarde cloud et les données de connexion Poop Thief de ce compte Google.',
 desc='Payé pour faire caca. Un jeu mobile qui chronomètre vos passages aux toilettes, calcule le butin et permet de collectionner des tenues de voleur.',
 h1='Payé pour<br>faire caca.',lead='Lancez le chrono, faites votre affaire et voyez combien vous avez repris au patron.',status='Version Android en préparation. Pas encore téléchargeable.',
 rt='Ticket de butin',pay='Salaire horaire',min='Minutes sur le trône',unit='min',got='Butin du passage',note='Pour rire seulement. Non remboursable en note de frais.',cur='EUR',rate=18,
 s1='Un appui en entrant, un ticket en sortant',caps=[('Caca ou pipi','Lancez depuis l’accueil et voyez le butin du jour d’un coup d’œil.'),('Restez assis, ça monte','Le montant grimpe chaque seconde pendant le chrono.'),('Des pièces contre des tenues','Gagnez des pièces avec les défis du jour et adoptez un look plus louche.')],
 s2='Même caca, nouvelle identité',s2p='Débloquez des tenues avec des trophées ou des pièces.',alts=['Poop Thief portant un sac d’argent','Tenue d’ange','Tenue de baseball','Tenue de magicien verte','Costume rose'],
 s3='Votre salaire reste votre secret',s3p='Le salaire et les passages aux toilettes restent par défaut sur votre téléphone, et vous pouvez profiter de tout le jeu sans vous connecter à un compte. Si vous changez de téléphone, à vous de décider d’activer ou non la sauvegarde Google.',s3a='Lire la politique de confidentialité',shot='Écran du jeu : ')}
E=html.escape
def url(l,p):return '/'+('' if l=='zh' else l+'/')+PATH[p]
def mailto(u,req=False):return 'mailto:'+MAIL+('?subject='+quote(u['subj'])+'&body='+quote(u['body']) if req else '?subject='+quote(u['brand']))
def inline(s,l):
    def link(m):
        a=m[2];h=url(l,a[1:]) if a[0]=='@' else a
        return f'<a href="{E(h)}">{m[1]}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,E(s,quote=False))
def prose(src,l):
    u=UI[l];out=[];toc=[];kind=None
    def close():
        nonlocal kind
        if kind:out.append(f'</{kind}>');kind=None
    for line in src.split('\n'):
        line=line.strip()
        m=re.match(r'(- |\d\. )(.*)',line)
        if m:
            k='ul' if m[1]=='- ' else 'ol'
            if kind!=k:close();out.append(f'<{k}>');kind=k
            out.append(f'<li>{inline(m[2],l)}</li>');continue
        close()
        if not line:continue
        if line.startswith('## '):out.append(f'<h3>{inline(line[3:],l)}</h3>')
        elif line.startswith('# '):
            i='s'+str(len(toc)+1);toc.append((i,line[2:]));out.append(f'<h2 id="{i}">{inline(line[2:],l)}</h2>')
        elif line in('{REQ}','{MAIL}'):
            r=line=='{REQ}'
            out.append(f'<div class="mail"><a class="button" href="{E(mailto(u,r))}">{u["req" if r else "mail"]}</a><span class="addr">{MAIL}</span></div>')
        else:out.append(f'<p>{inline(line,l)}</p>')
    close();return '\n'.join(out),toc
def shell(l,p,title,desc,main):
    u=UI[l];alts=''.join(f'<link rel="alternate" hreflang="{TAG[x]}" href="{SITE+url(x,p)}">' for x in LANGS)
    langs=''.join(f'<li><a href="{url(x,p)}" lang="{TAG[x]}" hreflang="{TAG[x]}"{" aria-current=true" if x==l else ""}>{NAME[x]}</a></li>' for x in LANGS)
    foot=''.join(f'<li><a href="{url(l,x)}"{" aria-current=page" if x==p else ""}>{u[x]}</a></li>' for x in PAGES[1:])
    return f'''<!doctype html>
<html lang="{TAG[l]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#ffbf30">
<link rel="canonical" href="{SITE+url(l,p)}">{alts}<link rel="alternate" hreflang="x-default" href="{SITE+url('en',p)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE+url(l,p)}"><meta property="og:image" content="{SITE}/img/icon.png">
<link rel="icon" href="/img/icon-64.png"><link rel="apple-touch-icon" href="/img/icon.png">
<link rel="stylesheet" href="/site.css">
</head>
<body class="{p}">
<a class="skip" href="#main">{u['skip']}</a>
<header><div class="wrap bar"><a class="brand" href="{url(l,'home')}"><img src="/img/icon-64.png" alt="" width="40" height="40">{u['brand']}</a>
<details class="langs"><summary><span class="sr">{u['lang']}: </span>{NAME[l]}</summary><ul>{langs}</ul></details></div></header>
<main id="main">{main}</main>
<footer><div class="wrap"><ul>{foot}</ul><p>© 2026 {u['brand']}</p></div></footer>
<script src="/site.js"></script>
</body>
</html>
'''
def home(l):
    u=UI[l]
    shots=''.join(f'<li><img src="/img/{k}-{l}.webp" alt="{E(u["shot"]+c[0])}" width="390" height="800"{"" if i==0 else " loading=lazy"}><h3>{c[0]}</h3><p>{c[1]}</p></li>' for i,(k,c) in enumerate(zip(('home','timer','shop'),u['caps'])))
    crew=''.join(f'<li><img src="/img/art-{k}.webp" alt="{E(a)}" width="480" height="480" loading="lazy"></li>' for k,a in list(zip((0,11,15,7,3),u['alts']))[1:])
    return f'''<section class="hero"><div class="wrap">
<div class="say"><h1>{u['h1']}</h1><p class="lead">{u['lead']}</p><p class="status">{u['status']}</p></div>
<img class="thief" src="/img/art-0.webp" alt="{E(u['alts'][0])}" width="480" height="480">
<form class="slip" data-lang="{TAG[l]}" data-cur="{u['cur']}"><h2>{u['rt']}</h2>
<label for="pay">{u['pay']} ({u['cur']})</label><input id="pay" type="number" inputmode="decimal" min="0" max="9999999" step="any" value="{u['rate']}">
<label for="min">{u['min']}</label><div class="range"><input id="min" type="range" min="1" max="60" value="10"><output id="mins" for="min">10 {u['unit']}</output></div>
<div class="sum"><span>{u['got']}</span><output id="loot" for="pay min" data-unit="{u['unit']}"></output></div>
<p>{u['note']}</p></form>
</div></section>
<section class="how"><div class="wrap"><h2>{u['s1']}</h2><ul class="shots">{shots}</ul></div></section>
<section class="crew"><div class="wrap"><h2>{u['s2']}</h2><p>{u['s2p']}</p><ul>{crew}</ul></div></section>
<section class="secret"><div class="wrap"><h2>{u['s3']}</h2><p>{u['s3p']}</p><a class="button" href="{url(l,'privacy')}">{u['s3a']}</a></div></section>'''
def doc(l,p):
    u=UI[l];src=getattr(policy,p.upper())[l];body,toc=prose(src,l)
    nav=''.join(f'<li><a href="#{i}">{E(t)}</a></li>' for i,t in toc)
    return f'''<div class="wrap paper"><article><h1>{u[p]}</h1><p class="date">{u['updated']}: {DATE[l]}</p>{body}</article>
<nav aria-label="{u['toc']}"><strong>{u['toc']}</strong><ul>{nav}</ul></nav></div>'''
def images(d):
    from PIL import Image
    d=Path(d);out=ROOT/'img';out.mkdir(exist_ok=True)
    for l in LANGS:
        for k in('home','timer','shop'):
            Image.open(d/f'w-{k}-{l}.png').convert('RGB').save(out/f'{k}-{l}.webp',quality=82,method=6)
    for k in(0,3,7,11,15):
        im=Image.open(d/f'art-{k}.png').convert('RGBA');im=im.crop(im.getbbox());s=max(im.size)
        c=Image.new('RGBA',(s,s));c.paste(im,((s-im.width)//2,s-im.height));c.resize((480,480),Image.LANCZOS).save(out/f'art-{k}.webp',quality=86,method=6)
    ic=Image.open(ROOT.parent/'iOS/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon.png').convert('RGB')
    ic.resize((512,512),Image.LANCZOS).save(out/'icon.png',optimize=True);ic.resize((64,64),Image.LANCZOS).save(out/'icon-64.png',optimize=True)
if '--images' in sys.argv:images(sys.argv[sys.argv.index('--images')+1])
def put(rel,text):
    f=ROOT/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text,encoding='utf-8',newline='\n')
urls=[]
for l in LANGS:
    for p in PAGES:
        u=UI[l];t=u['brand']+(' · Poop Thief' if l=='zh' else '') if p=='home' else u[p]+' · '+u['brand']
        d=u['desc'] if p=='home' else re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',getattr(policy,p.upper())[l].split('\n')[0])
        put(url(l,p).lstrip('/')+'index.html',shell(l,p,t,d,home(l) if p=='home' else doc(l,p)));urls.append(SITE+url(l,p))
u=UI['zh'];put('404.html',shell('zh','home','404 · Poop Thief','404','<div class="wrap paper lost"><article><h1>這間沒有人</h1><p>找不到這個頁面。This page does not exist.</p><p><a class="button" href="/">回首頁 / Home</a></p></article></div>'))
put('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{x}</loc></url>' for x in urls)+'</urlset>\n')
put('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n');put('.nojekyll','')
print(len(urls),'pages')
