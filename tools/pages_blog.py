"""Редакционные страницы прототипа. Не используют бренд и контакты старого проекта."""
from html import escape

INDEX = "blog/index.html"
ARTICLE = "blog/tugo-vklyuchayutsya-peredachi.html"
ARTICLE_FILE = ARTICLE.rsplit("/", 1)[-1]
TITLE = "Почему туго включаются передачи на механике?"
SUMMARY = ("Первая или задняя включается с усилием? Разбираем, как отличить признаки неполадки "
           "тросов и кулисы от проблем со сцеплением или коробкой.")
ARTICLES = [{
    "slug": ARTICLE_FILE,
    "title": TITLE,
    "summary": SUMMARY,
    "category": "Диагностика",
    "image": "blog-drive.svg",
    "alt": "Упрощённая схема: рычаг, пара тросов и механическая коробка передач.",
}]


def editor_head(title, description):
    return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#141b22">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title, quote=True)}">
<meta property="og:description" content="{escape(description, quote=True)}">
<link rel="stylesheet" href="../assets/styles.css">
<link rel="stylesheet" href="../assets/blog.css">
</head>
<body class="editorial">
<a class="skip" href="#main">Перейти к содержимому</a>
<header class="journal-header">
  <div class="wrap">
    <a class="journal-brand" href="../index.html" aria-label="На главную">
      <svg viewBox="0 0 40 40" width="36" height="36" aria-hidden="true"><rect width="40" height="40" rx="10" fill="currentColor"/><path d="M9 27c8 0 10-14 22-14" fill="none" stroke="#ef5a35" stroke-width="4" stroke-linecap="round"/></svg>
      <span>Советы и ремонты</span>
    </a>
    <nav aria-label="Основное меню"><a href="../index.html">Главная</a><a href="../remont-trosov.html">Услуги</a><a href="index.html">Блог</a></nav>
  </div>
</header>
'''


def editor_footer():
    return '''<footer class="journal-footer"><div class="wrap">
  <strong>Советы и ремонты</strong>
  <nav aria-label="Ссылки в подвале"><a href="index.html">Все статьи</a><a href="../diagnostika.html">Диагностика</a><a href="../index.html">Главная</a></nav>
</div></footer>
</body>
</html>
'''


def blog_index():
    cards = []
    for a in ARTICLES:
        cards.append(f'''<a class="journal-card" href="{escape(a["slug"], quote=True)}">
  <img src="../assets/{escape(a["image"], quote=True)}" alt="{escape(a["alt"], quote=True)}" width="800" height="420">
  <div class="journal-card-copy">
    <p class="eyebrow">{escape(a["category"])}</p>
    <h2>{escape(a["title"])}</h2>
    <p>{escape(a["summary"])}</p>
    <span class="journal-more">Читать статью <span aria-hidden="true">→</span></span>
  </div>
</a>''')
    return editor_head("Советы и ремонты | Блог", "Статьи о тросах КПП, кулисе и признаках неисправностей.") + f'''
<main id="main">
  <section class="journal-shelf">
    <div class="wrap">
      <ol class="crumbs" aria-label="Хлебные крошки"><li><a href="../index.html">Главная</a></li><li aria-current="page">Советы и ремонты</li></ol>
      <div class="journal-intro" data-enter>
        <p class="eyebrow"><b>●</b> Блог</p>
        <h1>Советы и ремонты</h1>
        <p class="lead">Как описать поломку, что проверить в первую очередь и когда обращаться в мастерскую.</p>
      </div>
      <div class="journal-feed">{''.join(cards)}</div>
    </div>
  </section>
</main>''' + editor_footer()


def blog_article():
    return editor_head(TITLE, SUMMARY) + f'''
<main id="main">
<article aria-labelledby="article-title">
  <header class="journal-hero">
    <div class="wrap">
      <ol class="crumbs" aria-label="Хлебные крошки"><li><a href="../index.html">Главная</a></li><li><a href="index.html">Советы и ремонты</a></li><li aria-current="page">Туго включаются передачи</li></ol>
      <div class="journal-hero-grid" data-enter>
        <div class="journal-intro">
          <p class="eyebrow"><b>●</b> Диагностика МКПП</p>
          <h1 id="article-title">{TITLE}</h1>
          <p class="lead">Запомните, на каких передачах туго идёт рычаг и меняется ли это после запуска двигателя. Эти наблюдения помогут мастеру понять, с чего начать проверку.</p>
          <a class="btn btn-primary" href="#symptoms">Сравнить симптомы</a>
        </div>
        <img class="journal-visual" src="../assets/blog-drive.svg" width="800" height="420" alt="Упрощённая схема: рычаг передаёт движение коробке через тросы." fetchpriority="high">
      </div>
    </div>
  </header>
  <div class="wrap journal-article-layout">
    <aside class="journal-aside">
      <nav aria-label="Оглавление статьи">
        <strong>В статье</strong>
        <a href="#symptoms">Как различить симптомы</a>
        <a href="#cable">Признаки проблем с тросом</a>
        <a href="#notes">Что сказать мастеру</a>
        <a href="#stop">Когда не ехать дальше</a>
      </nav>
    </aside>
    <div class="journal-body">
      <section id="symptoms">
        <h2>Меняется ли усилие после запуска двигателя?</h2>
        <p>Если на заглушённом моторе передачи входят легче, а на работающем туго включаются первая и задняя, стоит проверить, полностью ли выключается сцепление. Если усилие почти одинаковое, в том числе при заглушённом моторе, мастер проверит привод переключения: тросы, кулису и их крепления. Это подсказки для осмотра, а не диагноз.</p>
        <img class="journal-visual" src="../assets/blog-check.svg" width="800" height="310" alt="Сравнение двух условий: двигатель заглушён и двигатель работает." loading="lazy">
        <p>Если заедает или хрустит только одна передача, сообщите, какая именно. Причина может быть как в приводе, так и внутри коробки. Если передачи включаются с трудом, не давите на рычаг.</p>
        <p>Для конкретной машины сверяйтесь с её инструкцией: порядок включения задней передачи зависит от конструкции. Например, на некоторых моделях есть <a href="https://www.fordservicecontent.com/Ford_Content/vdirsnet/OwnerManual/Home/Content?ProcUid=G2143626&amp;Uid=G2143616&amp;buildtype=web%2F1000&amp;countryCode=USA&amp;div=f&amp;languageCode=en&amp;userMarket=USA&amp;vFilteringEnabled=False&amp;variantid=9196">фиксатор задней передачи</a>.</p>
      </section>
      <section id="cable">
        <h2>Какие признаки указывают на трос или кулису?</h2>
        <p>Рычаг заедает в одном направлении, перестал сам возвращаться к центру или неожиданно получил большой свободный ход. При таких симптомах мастер проверит крепления, втулки, наконечники и ход тросов. Например, слетевший наконечник и повреждённый трос могут ощущаться похоже, но требуют разного ремонта.</p>
        <p>Подробнее: <a href="../remont-trosov.html">ремонт тросов КПП</a> и <a href="../remont-kulis.html">ремонт кулисы</a>. Не заказывайте деталь только по одному симптому: сначала нужно определить причину.</p>
      </section>
      <section id="notes">
        <h2>Что сообщить мастеру</h2>
        <ul>
          <li>Марку, модель, год выпуска и тип коробки.</li>
          <li>Какие передачи включаются плохо и когда это впервые появилось.</li>
          <li>Есть ли разница на холодной и прогретой машине, при заглушённом и работающем моторе.</li>
          <li>Есть ли хруст, люфт или проблемы с педалью сцепления. Если недавно ремонтировали сцепление или коробку, скажите об этом.</li>
        </ul>
      </section>
      <section id="stop">
        <h2>Когда лучше не продолжать движение?</h2>
        <p>Если нельзя уверенно включить или выключить передачу, рычаг внезапно потерял связь с коробкой либо передача выскакивает, не продолжайте поездку. Остановитесь в безопасном месте и организуйте доставку машины в сервис. Для дальнейшего осмотра пригодится раздел <a href="../diagnostika.html">«Диагностика»</a>.</p>
      </section>
      <nav class="journal-related" aria-label="Куда перейти дальше">
        <a href="index.html">← Все статьи</a>
        <a href="../remont-trosov.html">Ремонт тросов КПП →</a>
      </nav>
    </div>
  </div>
</article>
</main>''' + editor_footer()


def related_block(slug):
    """Вход в блог с главной и естественная ссылка из смежных страниц."""
    if slug == "index.html":
        return f'''<section class="section band journal-entry" aria-labelledby="journal-entry-title"><div class="wrap">
  <div class="section-head"><p class="eyebrow"><b>●</b> Блог</p><h2 id="journal-entry-title">Советы и ремонты</h2>
  <p class="lead">Что подсказывают симптомы и какую информацию собрать перед обращением в мастерскую.</p></div>
  <div class="hero-actions"><a class="btn btn-primary" href="{INDEX}">Все статьи</a><a class="btn" href="{ARTICLE}">Почему туго включаются передачи?</a></div>
</div></section>'''
    if slug in {"diagnostika.html", "remont-trosov.html", "remont-kulis.html"}:
        return f'''<section class="section band" aria-labelledby="related-journal-title"><div class="wrap">
  <div class="section-head"><h2 id="related-journal-title">Читайте также</h2>
  <p><a href="{ARTICLE}">Почему туго включаются передачи на механике?</a></p></div>
</div></section>'''
    return ""
