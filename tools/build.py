"""Build the neutral GitHub Pages preview: python3 tools/build.py."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = "index.html"
BLOG = "blog/index.html"
ARTICLE = "blog/tugo-vklyuchayutsya-peredachi.html"
CABLE = "remont-trosov.html"
LINKAGE = "remont-kulis.html"
MAKE = "izgotovlenie-trosov.html"
CHECK = "diagnostika.html"
REGIONS = "po-belarusi.html"
GOMEL = "gomel.html"
CONTACT = "kontakty.html"
TITLE = "Почему туго включаются передачи на механике?"
URL = "https://dirol982.github.io/tros/"
NAV = [(CABLE,"Тросы"), (LINKAGE,"Кулисы"), (CHECK,"Диагностика"),
       (REGIONS,"По Беларуси"), (BLOG,"Блог")]
PHOTOS = {
    "shift": (1050,1110,"Рычаг механической коробки передач в салоне автомобиля",34271878),
    "work": (950,700,"Руки механика с инструментом под капотом автомобиля",8478256),
    "tools": (850,1000,"Механик выбирает инструмент из набора",3855223),
    "journal": (850,610,"Рычаг переключения передач крупным планом",23153122),
    "lever": (850,820,"Рычаг механической коробки передач и центральная консоль",33893142),
    "garage": (900,700,"Легковой автомобиль с открытым капотом в мастерской",8985917),
    "check": (720,730,"Рука водителя на рычаге переключения передач",8671289),
}
SERVICES = [
    (CABLE,"Ремонт тросов КПП","Проверка троса, оболочки и наконечников, если рычаг ходит туго или перестал включать передачи."),
    (LINKAGE,"Ремонт кулисы КПП","Проверка механизма рычага, если он люфтит, а положения передач стали нечёткими."),
    (MAKE,"Изготовление троса по образцу","Что понадобится, если трос нужной длины и с подходящими креплениями не найти."),
]

def arrow():
    return '<span aria-hidden="true">↗</span>'

def btn(path,text):
    return f'<a class="button" href="{path}">{text} {arrow()}</a>'

def textlink(path,text):
    return f'<a class="textlink" href="{path}">{text} {arrow()}</a>'

def photo(key, prefix="", hero=False):
    w,h,alt,_=PHOTOS[key]
    file=f'{prefix}assets/photo/{key}'
    attrs='fetchpriority="high"' if hero else 'loading="lazy"'
    sizes=' srcset="'+file+'-560.webp 560w, '+file+'.webp '+str(w)+'w" sizes="(max-width: 760px) 92vw, 48vw"' if key in ("shift","journal") else ''
    return f'<img width="{w}" height="{h}" alt="{alt}" data-source="stand-in" data-subject="{key}" {attrs} decoding="async" src="{file}.webp"{sizes}>'

def shell(path,title,description,body,hero_img="shift"):
    prefix = "../" if "/" in path else ""
    current = URL + path
    nav = "".join(
        f'<a href="{prefix}{url}"'+(' aria-current="page"' if url==path or (url==BLOG and path==ARTICLE) or (url==REGIONS and path==GOMEL) else '')+f'>{label}</a>'
        for url,label in NAV
    )
    brand = f'<a class="brand" href="{prefix}index.html" aria-label="Трос, главная"><svg viewBox="0 0 32 32" width="32" height="32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="currentColor"/><path d="M7 22c6 0 8-12 18-12M7 22h1m16-12h1" fill="none" stroke="#f6e7cf" stroke-width="2.8" stroke-linecap="round"/></svg> <span>трос<span class="brand-dot">.</span></span></a>'
    credits=" · ".join(f'<a href="https://www.pexels.com/photo/{id}/">{i}</a>' for i,id in enumerate(dict.fromkeys(data[3] for data in PHOTOS.values()),1))
    return f'''<!doctype html>
<html lang="ru" data-type="service">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Трос</title>
<meta name="description" content="{escape(description,quote=True)}">
<meta name="robots" content="noindex, follow">
<meta name="page-type" content="service">
<meta name="site-kind" content="other">
<meta name="theme-color" content="#f7f3eb">
<link rel="canonical" href="{current}">
<meta property="og:type" content="{'article' if path==ARTICLE else 'website'}">
<meta property="og:title" content="{escape(title,quote=True)}">
<meta property="og:description" content="{escape(description,quote=True)}">
<meta property="og:url" content="{current}">
<meta property="og:image" content="{URL}assets/photo/{hero_img}.webp">
<link rel="icon" type="image/svg+xml" href="{prefix}assets/mark.svg">
<link rel="stylesheet" href="{prefix}assets/styles.css">
<script src="{prefix}assets/app.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Перейти к содержимому</a>
<header class="sitehead"><div class="wrap mast">
{brand}
<button type="button" class="menu-toggle" aria-controls="topnav" aria-expanded="false"><span>Меню</span><svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M3 7h14M3 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
<nav class="topnav" id="topnav" aria-label="Главное меню">{nav}<a class="nav-contact" href="{prefix}{CONTACT}">Контакты {arrow()}</a></nav>
</div></header>
<main id="main" tabindex="-1">{body}</main>
<footer class="sitefoot"><div class="wrap">
<div class="footrow">{brand}<p>Тросы и кулисы МКПП<br>для легковых автомобилей.</p><nav aria-label="Ссылки в подвале"><a href="{prefix}{GOMEL}">Гомель</a><a href="{prefix}{BLOG}">Блог</a><a href="{prefix}{CONTACT}">Контакты</a></nav></div>
<div class="footnote"><span>Демонстрационная версия сайта</span><span>Иллюстративные фото Pexels: {credits}</span></div>
</div></footer>
</body></html>
'''

def split(kicker,title,intro,key,action="",prefix="",home=False):
    return f'''<section class="hero {'hero-home' if home else 'hero-inner'}"><div class="wrap hero-grid" data-enter>
<div class="hero-copy"><p class="kicker">{kicker}</p><h1>{title}</h1><p class="intro">{intro}</p>{action}</div>
<div class="frame hero-frame">{photo(key,prefix,True)}</div>
</div></section>'''

def rows(entries,prefix=""):
    return '<ul class="service-list">'+''.join(
        f'<li><a href="{prefix}{href}"><div><strong>{title}</strong><p>{description}</p></div>{arrow()}</a></li>'
        for href,title,description in entries)+"</ul>"

def information(kicker,heading,body,aside="",tone=""):
    return f'''<section class="section {tone}"><div class="wrap text-grid">
<div><p class="kicker">{kicker}</p><h2>{heading}</h2></div><div class="prose">{body}{aside}</div>
</div></section>'''

def faq(qa):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in qa)

def home():
    headline="Ремонт тросов<br>и кулис <em>КПП</em>"
    desc="Ремонт тросов переключения передач и кулис механических коробок легковых автомобилей."
    body=split("Механические коробки передач",headline,"Для легковых автомобилей. Если рычаг заедает, люфтит или не включает передачу, начните с проверки привода переключения.","shift",btn("#services","Посмотреть услуги"),home=True)
    body+=f'''<section id="services" class="section services"><div class="wrap">
<p class="kicker">Услуги</p><h2>Тросы и кулисы</h2>
<div class="services-grid"><div class="frame service-frame">{photo("work")}</div>{rows(SERVICES)}</div>
</div></section>
<section class="section symptom"><div class="wrap symptom-grid">
<div><p class="kicker">Диагностика</p><h2>Рычаг ходит туго?</h2><p class="intro">Обратите внимание, на каких передачах это происходит и меняется ли усилие после запуска двигателя. Эти признаки помогут отличить неполадку привода от проблемы со сцеплением.</p>{btn(CHECK,"Сравнить симптомы")}</div>
<div class="frame symptom-frame">{photo("check")}</div>
</div></section>
<section class="section region"><div class="wrap text-grid">
<div><p class="kicker">По Беларуси</p><h2>Ремонт из другого города</h2></div>
<div class="prose"><p class="intro">Если деталь уже снята, подготовьте фото её креплений и запишите модель, год выпуска и тип коробки. Условия передачи детали нужно уточнить заранее.</p>{textlink(REGIONS,"Как подготовить деталь")}{textlink(GOMEL,"Страница для Гомеля")}</div>
</div></section>
<section class="section"><div class="wrap">
<p class="kicker">Блог</p><h2>Советы и ремонты</h2>
<a class="story" href="{ARTICLE}"><div class="frame">{photo("journal")}</div><div class="story-copy"><h3>{TITLE}</h3><p>Что заметить до осмотра и когда лучше не продолжать поездку.</p><span class="textlink">Читать статью {arrow()}</span></div></a>
</div></section>'''
    return shell(HOME,"Ремонт тросов и кулис КПП",desc,body)

def service(path,title,lead,hero,heading,copy,related):
    body=split("Тросы и кулисы КПП",title,lead,hero,btn("#details","Что проверяют") if path!=MAKE else btn("#details","Что подготовить"))
    body+='<div id="details">'+information("Об услуге",heading,copy,tone="services")+'</div>'
    body+='<section class="section"><div class="wrap text-grid"><div><p class="kicker">Дальше</p><h2>По теме</h2></div>'+rows(related)+'</div></section>'
    return shell(path,title,lead,body,hero)

def region_page(path,city=False):
    title="Ремонт тросов КПП из Гомеля" if city else "Ремонт тросов КПП по Беларуси"
    lead=("Если вы в Гомеле и трос или кулиса уже сняты, начните с фотографий детали и данных автомобиля. Способ передачи согласуйте заранее." if city else
          "Если вы в другом городе, сначала уточните, можно ли передать снятую деталь на осмотр. Подготовьте фотографии и данные автомобиля.")
    body=split("Региональная страница" if city else "По Беларуси", title,lead,"tools",btn("#prep","Подготовить деталь"))
    body+='<div id="prep">'+information("Перед отправкой","Три вещи, которые стоит уточнить",
        '<ol class="steps"><li><strong>Что за автомобиль.</strong> Запишите марку, модель, год и тип коробки.</li><li><strong>Что за деталь.</strong> Сфотографируйте её целиком и отдельно оба крепления. Опишите неисправность.</li><li><strong>Куда и как передавать.</strong> Не отправляйте деталь без подтверждённого адреса и договорённости о возврате.</li></ol>',tone="services")+'</div>'
    body+=information("Дальше","Связанные страницы",rows([(REGIONS,"По Беларуси","Общие рекомендации для передачи деталей.")] if city else [(GOMEL,"Гомель","Как подготовиться к ремонту, если вы в Гомеле.")])+rows([(CABLE,"Ремонт тросов КПП","Что проверяют в тросе перед ремонтом."),(CONTACT,"Контакты","Где будут опубликованы данные мастерской.")]))
    return shell(path,title,lead,body,"tools")

def blog():
    lead="Что заметить, когда рычаг ведёт себя непривычно, и как описать симптомы мастеру."
    body=split("Блог","Советы и ремонты",lead,"journal",btn("tugo-vklyuchayutsya-peredachi.html","Читать статью"),"../")
    body+=information("Диагностика МКПП","Последняя статья",rows([(ARTICLE,TITLE,"Первая или задняя включается с усилием? Сравните симптомы перед осмотром.")],"../"),tone="services")
    return shell(BLOG,"Советы и ремонты",lead,body,"journal")

def article():
    lead="Первая или задняя включается с усилием? Что подсказывает состояние тросов и кулисы и когда стоит проверить сцепление."
    body=split("Блог / Диагностика МКПП",TITLE,lead,"lever",btn("#symptoms","Сравнить симптомы"),"../")
    body+=f'''<section class="section" id="symptoms"><div class="wrap article-grid">
<aside><nav aria-label="Оглавление статьи"><strong>В статье</strong><a href="#symptoms">Двигатель и усилие</a><a href="#cable">Привод переключения</a><a href="#notes">Что сказать мастеру</a><a href="#stop">Когда не ехать дальше</a></nav></aside>
<article class="prose">
<h2>Меняется ли усилие после запуска двигателя?</h2>
<p>Если при выключенном двигателе передачу включить проще, а при работающем первая и задняя включаются с усилием, стоит проверить, полностью ли выключается сцепление. Если усилие почти одинаковое, мастер проверит привод переключения: тросы, кулису и крепления. Это не диагноз, а подсказки для проверки.</p>
<img class="diagram" src="../assets/blog-check.svg" width="800" height="310" alt="Сравнение переключения передач с выключенным и работающим двигателем" loading="lazy">
<h2 id="cable">Какие признаки указывают на привод?</h2>
<p>Тугой ход рычага в одном направлении, заметный люфт или неполное включение ряда передач могут быть связаны с приводом. Мастер осмотрит <a href="../{CABLE}">тросы КПП</a> и <a href="../{LINKAGE}">механизм кулисы</a>. По одному симптому отличить их друг от друга нельзя.</p>
<img class="diagram" src="../assets/blog-drive.svg" width="800" height="420" alt="Схема: рычаг, пара тросов и механическая коробка передач" loading="lazy">
<h2 id="notes">Что сказать мастеру?</h2>
<p>Назовите модель и год выпуска автомобиля. Уточните, когда появилась проблема, с какими передачами она заметна и меняется ли усилие после запуска двигателя. Больше примеров есть на <a href="../{CHECK}">странице диагностики</a>.</p>
<h2 id="stop">Когда не ехать дальше?</h2>
<p>Если передачи перестали включаться, рычаг внезапно потерял сопротивление или передача самопроизвольно выключается в движении, остановитесь в безопасном месте и не продолжайте поездку до проверки.</p>
{textlink("index.html","Все статьи")}
</article></div></section>'''
    return shell(ARTICLE,TITLE,lead,body,"lever")

def diagnostics():
    lead="Тугой ход, люфт и пропавшая передача могут иметь разные причины. Сравните симптомы перед обращением в мастерскую."
    body=split("МКПП","Диагностика привода КПП",lead,"check",btn("#cases","Сравнить симптомы"))
    body+='<div id="cases">'+information("Три ситуации","На что обратить внимание",faq([
        ("Рычаг ходит туго даже при выключенном двигателе","Стоит проверить тросы, кулису и их крепления. По одному симптому точную причину не определить."),
        ("На работающем двигателе первая и задняя включаются хуже","Одна из возможных причин: сцепление выключается не полностью. Начать стоит с осмотра, а не с покупки троса."),
        ("Рычаг резко потерял сопротивление","Если передача не включается, остановитесь в безопасном месте и не продолжайте поездку до проверки.")]),tone="services")+'</div>'
    body+=information("Блог","Рычаг и педаль сцепления",f'<p>{TITLE}</p>'+textlink(ARTICLE,"Читать статью"))
    return shell(CHECK,"Диагностика привода КПП",lead,body,"check")

def contacts():
    lead="Контакты и порядок приёма новой мастерской пока не опубликованы. Не отправляйте детали на адрес из старой версии сайта."
    body=split("Контакты","Связь с мастерской",lead,"garage",btn(REGIONS,"Подготовить деталь к передаче"))
    return shell(CONTACT,"Контакты",lead,body,"garage")

def changes():
    lead="Новый дизайн сайта о ремонте тросов и кулис легковых автомобилей."
    return shell("izmeneniya.html","Обновление сайта",lead,split("Демонстрационная версия","Обновление сайта",lead,"garage",btn(HOME,"Вернуться на главную")),"garage")

def main():
    routes={
        HOME:home(), BLOG:blog(), ARTICLE:article(), CHECK:diagnostics(), REGIONS:region_page(REGIONS), GOMEL:region_page(GOMEL,True),
        CABLE:service(CABLE,"Ремонт тросов КПП","Трос передаёт движение рычага к механической коробке. Тугой ход и неполное включение передач могут быть связаны с тросом или креплениями.","work","Трос, оболочка и наконечники","<p>При осмотре проверяют, свободно ли ходит жила, цела ли оболочка и не появился ли люфт в наконечниках. Заклинивание рычага само по себе не доказывает, что трос неисправен.</p><p>Если деталь уже снята, пригодятся фото обоих концов и информация о модели автомобиля.</p>",[(CHECK,"Диагностика","Как сравнить симптомы."),(ARTICLE,TITLE,"Что меняется после запуска двигателя.")]),
        LINKAGE:service(LINKAGE,"Ремонт кулисы КПП","Люфт рычага или неясные положения передач могут быть связаны с механизмом переключения, который часто называют кулисой.","lever","Рычаг, втулки и крепления","<p>При осмотре проверяют люфт рычага, состояние шарниров, втулок и креплений. Если причина не в кулисе, проверяют натяжение и ход тросов.</p>",[(CABLE,"Ремонт тросов КПП","Когда проблема может быть в самом тросе."),(ARTICLE,TITLE,"Тугой рычаг: трос, кулиса или сцепление.")]),
        MAKE:service(MAKE,"Изготовление троса по образцу","Если штатный трос не найти, старый трос нужен как образец для проверки длины, хода и креплений.","tools","Старый трос и данные автомобиля","<p>Сохраните оболочку и наконечники, даже если трос оборван. Подготовьте фотографии обоих концов, модель автомобиля и тип коробки. Возможность изготовления уточняют после осмотра образца.</p>",[(CABLE,"Ремонт тросов КПП","Когда стоит рассмотреть восстановление."),
        (REGIONS,"По Беларуси","Как подготовить деталь к передаче.")]),
        CONTACT:contacts(), "izmeneniya.html":changes(),
    }
    for route,html in routes.items():
        target=ROOT/route
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(html,encoding="utf-8")
    print(f"Built {len(routes)} pages")

if __name__=="__main__":
    main()
