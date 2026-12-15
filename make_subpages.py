# index.html을 바탕으로 검색엔진용 하위 주소(/campus/ 등)를 만듭니다.
# index.html을 고친 뒤에는 항상 이 파일을 다시 실행하세요:  python3 make_subpages.py
import re, os
SITE='https://forestdaycare.co.kr'
PAGES=[
 ('campus','about-campus','시니어 캠퍼스, 숲','숲의 7대 핵심 서비스와 숲 서비스 5대 약속. 돌봄은 기본이고, 존중은 원칙이며, 감동은 우리의 경쟁력입니다.'),
 ('rehab','daycare-rehab','물리치료 · 재활','물리치료사 상주, 워킹슬링 보행 훈련, 물리치료 베드와 코끼리 자전거까지. 다시 내 발로 걷는 하루를 위한 재활 특화 데이케어.'),
 ('centers','daycare-b1','지점 안내','숲데이케어센터(상도동) · 더숲데이케어센터(봉천동) · 한강숲데이케어센터(노량진) 주야간보호 3개 센터 안내.'),
 ('homecare','homecare-intro','방문요양 21세기홈케어센터','2009년부터 이어 온 방문요양. 익숙한 집에서 이어지는 편안한 일상, 따뜻한 돌봄.'),
 ('guide','guide-process','이용 안내','장기요양등급 신청부터 이용 절차, 비용 안내, 자주 묻는 질문까지 한눈에 확인하세요.'),
 ('location','about-status','오시는 길','동작구 · 관악구 숲 · 더숲 · 한강숲 데이케어센터와 21세기홈케어센터의 위치와 연락처.'),
]
src=open('index.html',encoding='utf-8').read()
for slug,hash_,name,desc in PAGES:
  t=src
  t=re.sub(r'<title>[^<]*</title>',f'<title>{name} | 시니어캠퍼스 숲</title>',t,1)
  t=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',t,1)
  t=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{SITE}/{slug}/">',t,1)
  t=re.sub(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{SITE}/{slug}/">',t,1)
  t=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{name} | 시니어캠퍼스 숲">',t,1)
  t=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{desc}">',t,1)
  t=t.replace('<head>',f'<head>\n<base href="/">\n<script>if(!location.hash)history.replaceState(null,"",location.pathname+"#{hash_}");</script>',1)
  os.makedirs(slug,exist_ok=True); open(f'{slug}/index.html','w',encoding='utf-8').write(t)
sm=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',f'  <url><loc>{SITE}/</loc><changefreq>weekly</changefreq><priority>1.0</priority></url>']
sm+= [f'  <url><loc>{SITE}/{s}/</loc><changefreq>monthly</changefreq><priority>0.8</priority></url>' for s,*_ in PAGES]
sm.append('</urlset>'); open('sitemap.xml','w').write('\n'.join(sm)+'\n')
print('ok', [p[0] for p in PAGES])
