"""Посадочная страница для заказов из Гомеля."""
from layout import COMPANY, HOURS, ICON_CHAT, ICON_PHONE, MAIN, SITE, VIBER, faq_html

SLUG = "gomel.html"
URL = f"{SITE}/{SLUG}"


def gomel():
    description = ("Ремонт тросов КПП и кулис для Гомеля: отправьте снятую деталь в Минск. "
                   "Ремонт до 24 часов после получения, гарантия 12 месяцев.")
    faq = [
        ("Где находится мастерская?",
         "Мастерская «ТехноЛекарь» находится в Минске. Из Гомеля принимаем снятые детали с пересылкой."),
        ("Что сообщить для оценки ремонта?",
         "Назовите марку, модель и год выпуска автомобиля, опишите неисправность. "
         "Если трос уже снят, пришлите фото детали целиком и обоих наконечников."),
        ("Когда я получу деталь обратно?",
         "Ремонт выполняем до 24 часов после получения детали мастерской. "
         "Пересылка в обе стороны занимает дополнительное время и зависит от выбранного способа."),
        ("Что делать, если восстановить трос нельзя?",
         "Спросите мастера, можно ли изготовить новый трос по размерам. "
         "Сохраните старую деталь: она может пригодиться как образец."),
    ]
    page = {
        "slug": SLUG,
        "title": f"Ремонт тросов КПП для Гомеля с пересылкой | {COMPANY}",
        "description": description,
        "crumbs": "Гомель",
        "parent_crumbs": [("По Беларуси", "po-belarusi.html")],
        "stylesheet": "assets/gomel.css",
        "share_image": f"{SITE}/assets/gomel-cable.webp",
        "schema": [{
            "@type": "Service",
            "@id": f"{URL}#service",
            "name": "Ремонт тросов КПП и кулис для Гомеля",
            "url": URL,
            "description": description,
            "provider": {"@id": f"{SITE}/#org"},
            "areaServed": {"@type": "City", "name": "Гомель",
                           "containedInPlace": {"@type": "Country", "name": "Беларусь"}},
        }],
    }
    body = f"""
<section class="hero gomel-hero" aria-labelledby="gomel-title" data-enter>
  <div class="wrap">
    <ol class="crumbs" aria-label="Хлебные крошки">
      <li><a href="index.html">Главная</a></li>
      <li><a href="po-belarusi.html">По Беларуси</a></li>
      <li aria-current="page">Гомель</li>
    </ol>
    <div class="hero-grid gomel-hero-grid">
      <div class="hero-copy">
        <p class="eyebrow"><b>●</b> Приём деталей из Гомеля</p>
        <h1 id="gomel-title">Ремонт тросов КПП и кулис <span>для Гомеля</span></h1>
        <p class="lead">Передайте снятую деталь в мастерскую в Минске. Восстановим её и отправим обратно. Ехать в Минск не нужно.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#order">Узнать стоимость</a>
          <a class="btn" href="#shipping">Как отправить</a>
        </div>
      </div>
      <figure class="gomel-figure">
        <img src="assets/gomel-cable.webp" width="725" height="290" alt="Тросы переключения передач с креплениями" fetchpriority="high">
      </figure>
    </div>
  </div>
</section>
<section class="section band gomel-section" id="shipping" aria-labelledby="gomel-shipping">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow"><b>●</b> Пересылка детали</p>
      <h2 id="gomel-shipping">Как отправить трос из Гомеля</h2>
      <p class="lead">Перед отправкой свяжитесь с мастером. Уточним адрес и договоримся, как принять и вернуть деталь.</p>
    </div>
    <div class="gomel-route" aria-label="Маршрут детали: из Гомеля в мастерскую в Минске и обратно">
      <span>Гомель</span><span class="gomel-route-line" aria-hidden="true"></span><span>Минск</span>
    </div>
    <ol class="steps">
      <li><h3>Опишите поломку</h3><p>Назовите модель и год выпуска авто. Если деталь снята, сфотографируйте её целиком и оба наконечника.</p></li>
      <li><h3>Согласуйте отправку</h3><p>Доступны почта, поезд и маршрутка по договорённости. Упакуйте трос так, чтобы не перегнуть оплётку.</p></li>
      <li><h3>Передайте номер отправления</h3><p>Сообщите номер посылки или рейса, чтобы мы знали, когда ждать деталь.</p></li>
      <li><h3>Получите деталь обратно</h3><p>Ремонт занимает до 24 часов после получения. Время в пути в этот срок не входит.</p></li>
    </ol>
  </div>
</section>
<section class="section gomel-section" aria-labelledby="gomel-services">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow"><b>●</b> Услуги мастерской</p>
      <h2 id="gomel-services">Что можно отправить в ремонт</h2>
      <p class="lead">Если неясно, в тросе проблема или в кулисе, расскажите мастеру, как ведёт себя рычаг. На восстановленные детали действует гарантия 12 месяцев.</p>
    </div>
    <div class="transport">
      <a class="svc gomel-card" href="remont-trosov.html"><span class="code">01</span><h3>Тросы КПП и ручника</h3><p>Тросы выбора и включения передач, а также привода стояночного тормоза.</p><span class="more">Ремонт тросов</span></a>
      <a class="svc gomel-card" href="remont-kulis.html"><span class="code">02</span><h3>Кулисы КПП</h3><p>Восстанавливаем механизм переключения передач, если рычаг люфтит или заедает.</p><span class="more">Ремонт кулис</span></a>
      <a class="svc gomel-card" href="izgotovlenie-trosov.html"><span class="code">03</span><h3>Тросы по образцу</h3><p>Если старый трос не восстановить, уточните возможность изготовления по образцу или размерам.</p><span class="more">Изготовление тросов</span></a>
    </div>
  </div>
</section>
<section class="section band gomel-section" aria-labelledby="gomel-faq">
  <div class="wrap gomel-faq-layout">
    <div class="section-head"><h2 id="gomel-faq">Вопросы перед отправкой</h2></div>
    {faq_html(faq)}
  </div>
</section>
<section class="section gomel-section gomel-contact" id="order" aria-labelledby="gomel-order">
  <div class="wrap">
    <div class="panel">
      <p class="eyebrow"><b>●</b> Связь с мастерской</p>
      <h2 id="gomel-order">Узнать стоимость и куда отправить деталь</h2>
      <p class="lead">Позвоните или напишите в Viber. Скажите, что вы из Гомеля, и опишите неисправность.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="tel:{MAIN['tel']}">{ICON_PHONE} {MAIN['text']}</a>
        <a class="btn" href="{VIBER}">{ICON_CHAT} Написать в Viber</a>
      </div>
      <p class="muted">{HOURS}. <a href="kontakty.html">Контакты мастерской в Минске</a>.</p>
    </div>
  </div>
</section>"""
    return page, body
