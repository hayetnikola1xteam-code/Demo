"""Builds the Taptop site: the country chooser (index.html) and, for each country,
<cc>/index.html (landing page) and <cc>/apply.html (questions -> Telegram/WhatsApp).

Run from the repository root:  python3 _build/build.py
Country texts and numbers live in COUNTRIES below. Contacts live in assets/contacts.js.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COUNTRIES = {
    "iq": dict(name="العراق", cur="د.ع", start="100,000 د.ع",
               sale1=("10,000", "300"), sale2=("25,000", "750"),
               rows=[("رصيد الهاتف", "6,000,000", "3%", "180,000"),
                     ("باقات الإنترنت", "3,000,000", "4%", "120,000"),
                     ("البطاقات الرقمية", "1,000,000", "5%", "50,000")],
               total=("10,000,000", "350,000"),
               day2=("10,000", "300"), week=[("25,000", "750"), ("15,000", "600"), ("10,000", "500")],
               people=[("علي", "بغداد"), ("زينب", "البصرة"), ("حسين", "النجف"), ("مريم", "أربيل")]),
    "sa": dict(name="السعودية", cur="ر.س", start="300 ر.س",
               sale1=("50", "1.50"), sale2=("100", "3.00"),
               rows=[("رصيد الهاتف", "15,000", "3%", "450"),
                     ("باقات الإنترنت", "8,000", "4%", "320"),
                     ("البطاقات الرقمية", "4,000", "5%", "200")],
               total=("27,000", "970"),
               day2=("100", "3"), week=[("200", "6"), ("150", "6"), ("100", "5")],
               people=[("فهد", "الرياض"), ("نورة", "جدة"), ("خالد", "الدمام"), ("سارة", "مكة")]),
    "bh": dict(name="البحرين", cur="د.ب", start="30 د.ب",
               sale1=("5", "0.15"), sale2=("10", "0.30"),
               rows=[("رصيد الهاتف", "1,500", "3%", "45"),
                     ("باقات الإنترنت", "800", "4%", "32"),
                     ("البطاقات الرقمية", "400", "5%", "20")],
               total=("2,700", "97"),
               day2=("10", "0.30"), week=[("20", "0.60"), ("15", "0.60"), ("10", "0.50")],
               people=[("أحمد", "المنامة"), ("فاطمة", "المحرق"), ("يوسف", "الرفاع"), ("ليلى", "مدينة عيسى")]),
    "ps": dict(name="فلسطين", cur="₪", start="300 ₪",
               sale1=("50", "1.50"), sale2=("100", "3.00"),
               rows=[("رصيد الهاتف", "12,000", "3%", "360"),
                     ("باقات الإنترنت", "6,000", "4%", "240"),
                     ("البطاقات الرقمية", "3,000", "5%", "150")],
               total=("21,000", "750"),
               day2=("100", "3"), week=[("200", "6"), ("150", "6"), ("100", "5")],
               people=[("محمد", "رام الله"), ("ريم", "نابلس"), ("سامي", "الخليل"), ("هبة", "جنين")]),
    "ye": dict(name="اليمن", cur="ر.ي", start="50,000 ر.ي",
               sale1=("2,000", "60"), sale2=("5,000", "150"),
               rows=[("رصيد الهاتف", "900,000", "3%", "27,000"),
                     ("باقات الإنترنت", "500,000", "4%", "20,000"),
                     ("البطاقات الرقمية", "200,000", "5%", "10,000")],
               total=("1,600,000", "57,000"),
               day2=("5,000", "150"), week=[("10,000", "300"), ("8,000", "320"), ("4,000", "200")],
               people=[("عمر", "صنعاء"), ("أمل", "عدن"), ("صالح", "تعز"), ("منى", "المكلا")]),
}
ORDER = ["ps", "iq", "sa", "bh", "ye"]
FLAG = "https://flagcdn.com/w160/{cc}.png"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900'
         '&family=Tajawal:wght@400;500;700&display=swap" rel="stylesheet">')
TG_SVG = ('<svg viewBox="0 0 24 24"><path d="M9.8 15.6l-.4 5.3c.6 0 .8-.2 1.1-.5l2.6-2.5 5.4 4c1 .6 1.7.3 2-.9l3.6-16.9c.3-1.5-.6-2.1-1.6-1.7'
          'L1.2 10.4c-1.4.6-1.4 1.4-.2 1.8l5.4 1.7L18.9 6c.6-.4 1.1-.2.7.2"/></svg>')
WA_SVG = ('<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3'
          'A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4'
          'l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2'
          '.2-.6.2-1.1.1-1.2l-.5-.2z"/></svg>')


def head(title, up=""):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="icon" type="image/png" href="{up}assets/blink-logo.png">
{FONTS}
<link rel="stylesheet" href="{up}assets/style.css">
</head>"""


def scripts(up="../"):
    return f'<script src="{up}assets/contacts.js"></script>\n<script src="{up}assets/main.js"></script>'


# ---------------------------------------------------------------- country chooser
def chooser():
    cards = "\n".join(
        f'      <a class="cc-card" href="{cc}/" data-cc="{cc}"><img src="{FLAG.format(cc=cc)}" alt=""><b>{COUNTRIES[cc]["name"]}</b></a>'
        for cc in ORDER)
    return head("Taptop — اختر بلدك") + f"""
<body class="chooser">
<style>
  .chooser{{min-height:100vh;display:flex;flex-direction:column}}
  .chooser main{{flex:1;display:grid;place-items:center;padding:40px 20px;position:relative;overflow:hidden;background:
    radial-gradient(ellipse 50% 50% at 80% 20%,rgba(16,185,129,.22),transparent 70%),
    radial-gradient(ellipse 40% 40% at 15% 85%,rgba(251,191,36,.1),transparent 70%)}}
  .box{{position:relative;z-index:2;text-align:center;max-width:900px}}
  .box .logo{{justify-content:center;font-size:34px;margin-bottom:22px}}.box .logo img{{width:58px;height:58px}}
  .box h1{{font-size:clamp(32px,5vw,52px);font-weight:900;line-height:1.3}}
  .box p{{color:var(--muted);font-size:18px;margin:10px 0 36px}}
  .cc-grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}}
  .cc-card{{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px 12px;display:flex;flex-direction:column;align-items:center;gap:12px;transition:.2s}}
  .cc-card img{{width:84px;height:56px;object-fit:cover;border-radius:8px;box-shadow:0 6px 16px rgba(0,0,0,.4)}}
  .cc-card b{{font-family:'Cairo';font-size:19px}}
  .cc-card:hover,.cc-card.last{{border-color:var(--p2);transform:translateY(-4px);box-shadow:0 10px 30px rgba(16,185,129,.25)}}
  .cc-card.last::after{{content:"آخر اختيار";font-size:11px;color:var(--p1)}}
  @media (max-width:760px){{.cc-grid{{grid-template-columns:repeat(2,1fr)}}}}
</style>
<main>
  <div class="coins" aria-hidden="true"></div>
  <div class="box">
    <div class="logo"><img src="assets/blink-logo.png" alt="">Tap<span>top</span></div>
    <h1>اختر بلدك</h1>
    <p>كن وكيل شحن رصيد مع Taptop — اختر بلدك لمشاهدة التفاصيل الخاصة به.</p>
    <div class="cc-grid">
{cards}
    </div>
  </div>
</main>
<footer><div class="wrap fineprint">Taptop — مشروع توضيحي. الأرقام والأسماء أمثلة.</div></footer>
<script>
  try {{ const last = localStorage.getItem('taptop-country');
        const el = last && document.querySelector('.cc-card[data-cc="' + last + '"]'); if (el) el.classList.add('last'); }} catch(e) {{}}
</script>
<script src="assets/main.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------- landing page
def landing(cc):
    c = COUNTRIES[cc]
    n, cur = c["name"], c["cur"]
    rows = "\n".join(f'          <tr><td>{a}</td><td>{b} {cur}</td><td>{p}</td><td class="money">{m} {cur}</td></tr>'
                     for a, b, p, m in c["rows"])
    week = "".join(f'<div class="pillx{cls}"><b>{a} {cur}</b><span>+{b}</span></div>'
                   for (a, b), cls in zip(c["week"], ["", " f1", " f2"]))
    people = c["people"]
    quotes = ["صرت أشحن رصيد لأهل الحي من الهاتف، وكل عملية تضيف لي عمولة صغيرة تتجمع آخر الشهر.",
              "التطبيق سهل جدًا، أختار الشبكة والمبلغ وتتم العملية خلال ثوانٍ.",
              "بدأت بعمل إضافي بعد الدوام، والآن عندي زبائن ثابتين كل يوم.",
              "الدعم ساعدني في البداية، وكل العمولات واضحة داخل التطبيق."]
    since = ["٦ أشهر", "سنة", "٣ أشهر", "٨ أشهر"]
    tcards = "\n".join(
        f'      <div class="t-card reveal"><div class="who"><div class="avatar">{av}</div><div><h4>{nm}</h4><small>{city} · مع Taptop منذ {s}</small></div></div><p>{q}</p></div>'
        for (nm, city), q, s, av in zip(people, quotes, since, ["👨🏻", "👩🏻", "🧔🏻", "👩🏽"]))
    return head(f"Taptop {n} — كن وكيل شحن رصيد", "../") + f"""
<body data-country="{cc}">

<nav>
  <div class="wrap">
    <a href="./" class="logo"><img src="../assets/blink-logo.png" alt="">Tap<span>top</span></a>
    <div class="links"><a href="#about">عن الفرصة</a><a href="#benefits">المزايا</a><a href="#income">العمولات</a><a href="#how">كيف تبدأ</a></div>
    <a href="../" class="country-pill" title="تغيير البلد"><img src="{FLAG.format(cc=cc)}" alt="">{n} ▾</a>
    <a href="apply.html" class="btn">أريد أن أصبح وكيلًا</a>
  </div>
</nav>

<!-- HERO -->
<header class="hero">
  <div class="coins" aria-hidden="true"></div>
  <div class="wrap">
    <div>
      <div class="eyebrow">Taptop {n} • برنامج الوكلاء</div>
      <h1>اشحن الرصيد<br><span class="grad">واربح من<br>كل عملية.</span></h1>
      <p class="lead">كن وكيل Taptop في {n}: اشحن رصيد الهاتف وباقات الإنترنت لزبائنك من تطبيق واحد، واحصل على عمولة مع كل عملية شحن.</p>
      <div class="cta-box">
        <a href="apply.html" class="btn">أريد أن أصبح وكيلًا</a>
        <div class="cta-note"><span class="ico">📱</span><span>جميع الشبكات المحلية — تطبيق واحد<br>ابدأ من هاتفك اليوم</span></div>
      </div>
    </div>
    <div class="visual">
      <div class="orbit o1"></div><div class="orbit o2"></div>
      <div class="phone"><div class="screen" style="background-image:url(../assets/screen-{cc}.png)"></div></div>
      <div class="tagline">TAP. TOP UP. EARN.</div>
    </div>
  </div>
</header>

<!-- ABOUT -->
<section id="about">
  <div class="wrap">
    <div class="about reveal">
      <div class="eyebrow">من هو وكيل Taptop؟</div>
      <h2 class="h2">أنت تشحن الرصيد لزبائنك<br>من خلال تطبيق Taptop</h2>
      <p class="sub">يطلب الزبون شحن رصيد أو باقة إنترنت، تختار الشبكة والمبلغ في التطبيق، ويصل الرصيد فورًا. تحصل على عمولة من كل عملية، وتظهر جميع أرباحك داخل التطبيق.</p>
      <div class="stage">
        <div class="float-card fc1"><span class="pill">عمولتك +{c["sale1"][1]} {cur}</span><b>{c["sale1"][0]} {cur}</b><h4>شحن رصيد</h4><small>تمت بنجاح ✓</small></div>
        <div class="float-card fc2"><span class="pill">عمولتك +{c["sale2"][1]} {cur}</span><b>{c["sale2"][0]} {cur}</b><h4>باقة إنترنت</h4><small>تمت بنجاح ✓</small></div>
        <div class="mini-phone" style="background-image:url(../assets/screen-{cc}.png)"></div>
      </div>
    </div>
  </div>
</section>

<!-- REQUIREMENTS -->
<section style="padding-top:20px">
  <div class="wrap">
    <div class="head-row reveal">
      <div><div class="eyebrow">بداية بسيطة</div><h2 class="h2">ما الذي تحتاجه للبدء؟</h2></div>
      <p class="muted">ثلاثة أشياء فقط.</p>
    </div>
    <div class="grid3">
      <div class="card reveal"><div class="num">01</div><div class="icon">📱</div><h3>هاتف ذكي</h3><p>لتشغيل تطبيق Taptop وتنفيذ عمليات الشحن لزبائنك.</p></div>
      <div class="card reveal"><div class="num">02</div><div class="icon">💳</div><h3>رصيد بدء العمل</h3><p>مثال: {c["start"]} — يبقى في حسابك وتستخدمه لتنفيذ عمليات الشحن.</p></div>
      <div class="card reveal"><div class="num">03</div><div class="icon">⏰</div><h3>وقت والتزام</h3><p>ساعتان إلى أربع ساعات يوميًا لخدمة زبائنك.</p></div>
    </div>
  </div>
</section>

<!-- BENEFITS -->
<section id="benefits" style="padding-top:20px">
  <div class="wrap">
    <div class="eyebrow reveal">لماذا Taptop؟</div>
    <h2 class="h2 reveal" style="margin-bottom:40px">ما الذي ستحصل عليه</h2>
    <div class="grid3">
      <div class="card reveal"><div class="big-icon">💰</div><h3>عمولة على كل عملية</h3><p>عمولة على شحن الرصيد وباقات الإنترنت والبطاقات الرقمية.</p></div>
      <div class="card reveal"><div class="big-icon">📶</div><h3>جميع الشبكات</h3><p>اشحن لجميع شبكات الاتصال المحلية في {n} من مكان واحد.</p></div>
      <div class="card reveal"><div class="big-icon">⚡</div><h3>شحن فوري</h3><p>يصل الرصيد إلى الزبون خلال ثوانٍ، على مدار الساعة.</p></div>
    </div>
    <div class="grid2">
      <div class="card row reveal"><div><h3>دعم وتدريب</h3><p>نشرح لك التطبيق خطوة بخطوة ونرافقك في البداية.</p></div><div class="big-icon">🎧</div></div>
      <div class="card row reveal"><div><h3>نمُوّ وتوسّع</h3><p>كوّن فريقك من الوكلاء وزِد دخلك مع الوقت.</p></div><div class="big-icon">📈</div></div>
    </div>
  </div>
</section>

<!-- INCOME -->
<section id="income" style="padding-top:20px">
  <div class="wrap">
    <div class="eyebrow reveal">جدول الدخل</div>
    <h2 class="h2 reveal">كم يمكنك أن تكسب؟</h2>
    <p class="reveal muted" style="font-size:18px;max-width:720px">مثال توضيحي لوكيل في {n}، بمجموع عمليات شهرية قدره <b style="color:#fff">{c["total"][0]} {cur}</b>.</p>
    <div class="income">
      <div class="table-card reveal">
        <table>
          <tr><th>نوع العملية</th><th>قيمة العمليات</th><th>العمولة</th><th>دخلك</th></tr>
{rows}
          <tr class="sum"><td>الإجمالي الشهري</td><td>{c["total"][0]} {cur}</td><td>—</td><td>{c["total"][1]} {cur}</td></tr>
        </table>
        <div class="total-big"><div><small>إجمالي الدخل في هذا المثال</small><b>{c["total"][1]} {cur}</b></div><span>شهريًا</span></div>
        <p class="note">مثال حسابي توضيحي؛ الأرقام ونِسب العمولة غير نهائية وقد تختلف.</p>
      </div>
      <div class="chat reveal">
        <div class="who"><div class="avatar">👨🏻‍💼</div><div><b>مشرف Taptop {n}</b><small>متصل الآن</small></div></div>
        <div class="bubble">دخلك يعتمد على عدد عمليات الشحن التي تنفّذها، ولا يوجد دخل ثابت.</div>
        <div class="bubble">في هذا المثال، عمليات بقيمة <em>{c["total"][0]} {cur}</em> شهريًا تعطيك حوالي <em>{c["total"][1]} {cur}</em>.</div>
        <a href="apply.html" class="btn block">أريد أن أصبح وكيلًا</a>
      </div>
    </div>
  </div>
</section>

<!-- HOW -->
<section id="how" style="padding-top:20px">
  <div class="wrap">
    <div class="center"><div class="eyebrow reveal">مثال توضيحي</div><h2 class="h2 reveal">كيف تبدأ؟</h2></div>
    <div class="days">
      <div class="day reveal"><div class="panel"><span class="badge">اليوم 1</span><div class="ready"><i>✓</i>جاهز للشحن</div></div>
        <h3>التسجيل</h3><p>تواصلت معنا، فعّلنا حسابك في التطبيق، وشرحنا لك طريقة العمل.</p></div>
      <div class="day reveal"><div class="panel"><span class="badge">اليوم 2</span><div class="center"><div class="pillx"><b>{c["day2"][0]} {cur}</b><span>تم الشحن</span></div><div class="plus">+{c["day2"][1]} {cur}</div></div></div>
        <h3>أول عملية شحن</h3><p>طلب جارك شحن رصيد بقيمة {c["day2"][0]} {cur}، نفّذتها خلال ثوانٍ وحصلت على عمولتك.</p></div>
      <div class="day reveal"><div class="panel"><span class="badge">الأيام 3–7</span><div>{week}</div></div>
        <h3>زبائن كل يوم</h3><p>عرف الناس أنك تشحن الرصيد، وصارت الطلبات تصلك يوميًا من الحي والعمل.</p></div>
    </div>
    <a href="apply.html" class="btn block reveal" style="font-size:18px">أريد أن أصبح وكيلًا</a>
  </div>
</section>

<!-- ROADMAP -->
<section style="padding-top:20px">
  <div class="wrap">
    <div class="center"><div class="eyebrow reveal">الفرص</div><h2 class="h2 reveal">من عمل إضافي إلى نقطة شحن معروفة</h2></div>
    <div class="road reveal">
      <div>
        <div class="stage-card"><span class="tag">الشهر الأول</span><p>تتعلّم التطبيق وتبني أول قائمة زبائن.</p><ul><li>🕓 2–4 ساعات يوميًا</li></ul></div>
        <div class="stage-card"><span class="tag">بعد 6 أشهر</span><p>زبائن ثابتون وعمليات أكثر، وتضيف البطاقات الرقمية والباقات.</p><ul><li>🕓 2–3 ساعات يوميًا</li></ul></div>
        <div class="stage-card"><span class="tag">بعد سنة</span><p>تكوّن فريقًا من الوكلاء في منطقتك وتتابع عملياتهم.</p><ul><li>🕓 مرن</li></ul></div>
      </div>
      <div class="side">كل عملياتك وأرباحك في تطبيق واحد على هاتفك<br>⤵
        <div class="hand-phone" style="background-image:url(../assets/screen-{cc}.png)"></div>
      </div>
    </div>
  </div>
</section>

<!-- TESTIMONIALS -->
<section style="padding-top:20px">
  <div class="wrap center">
    <div class="eyebrow reveal">آراء الوكلاء</div>
    <h2 class="h2 reveal">ماذا يقول وكلاؤنا؟</h2>
    <small class="muted">شخصيات وآراء توضيحية</small>
    <div class="grid4">
{tcards}
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="final">
  <div class="wrap">
    <div>
      <div class="eyebrow">هل أنت مستعد؟</div>
      <h2>ابدأ اليوم<br>كوكيل Taptop<br>في {n}</h2>
      <a href="apply.html" class="btn" style="font-size:18px">ابدأ الآن</a>
      <small>أجب عن ثلاثة أسئلة سريعة ثم تواصل معنا مباشرة.</small>
    </div>
    <div class="big-emoji">📲</div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="top"><a href="./" class="logo"><img src="../assets/blink-logo.png" alt="">Tap<span>top</span></a><a href="../" class="country-pill"><img src="{FLAG.format(cc=cc)}" alt="">تغيير البلد</a></div>
    <div class="cols">
      <div><h4>Taptop</h4><a href="#about">عن الفرصة</a><a href="#benefits">المزايا</a></div>
      <div><h4>كيف تبدأ</h4><a href="#income">جدول الدخل</a><a href="apply.html">التقديم</a></div>
      <div><h4>ملاحظة</h4><p>Taptop مشروع توضيحي. جميع الأرقام والأسماء والآراء في هذه الصفحة أمثلة.</p></div>
    </div>
    <p class="fineprint">© 2026 Taptop</p>
  </div>
</footer>

<a class="float-tg" data-tg aria-label="Telegram">{TG_SVG}</a>
{scripts()}
</body>
</html>
"""


# ---------------------------------------------------------------- questions page
def apply_page(cc):
    n = COUNTRIES[cc]["name"]
    return head(f"Taptop {n} — طلب الانضمام", "../") + f"""
<body data-country="{cc}">
<style>
  .page{{max-width:1100px;margin:0 auto;padding:60px 24px;display:grid;grid-template-columns:340px 1fr;gap:60px;align-items:start}}
  .side h1{{font-size:44px;font-weight:900;line-height:1.4;margin:10px 0 16px}}
  .steps{{list-style:none;margin:34px 0;display:flex;flex-direction:column;gap:20px}}
  .steps li{{display:flex;align-items:center;gap:14px;color:var(--muted);font-weight:600}}
  .steps .n{{width:38px;height:38px;border-radius:50%;border:1px solid var(--line);background:var(--card);display:grid;place-items:center;font-weight:800;font-family:'Cairo'}}
  .steps li.on{{color:var(--p1)}}.steps li.on .n{{background:linear-gradient(180deg,var(--p1),var(--p2));color:#03251a;border-color:var(--p2)}}
  .steps li.done .n{{background:var(--p3);color:#fff;border-color:var(--p3)}}
  .qcard{{background:var(--card);border:1px solid var(--line);border-radius:28px;padding:36px;box-shadow:0 20px 50px rgba(0,0,0,.5)}}
  .qcard .top{{color:var(--muted);font-size:13px;padding-bottom:18px;border-bottom:1px solid var(--line);margin-bottom:24px;display:flex;justify-content:space-between;align-items:center}}
  .prog-label{{color:var(--muted);font-size:13px}}
  .prog{{display:flex;gap:8px;margin:6px 0 28px}}.prog i{{flex:1;height:4px;border-radius:4px;background:var(--line)}}.prog i.on{{background:linear-gradient(90deg,var(--p1),var(--p2))}}
  .q{{display:none}}.q.show{{display:block;animation:fade .35s ease}}
  @keyframes fade{{from{{opacity:0;transform:translateY(10px)}}}}
  .q h3{{font-size:22px;font-weight:800;margin-bottom:18px}}
  .opt{{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin-bottom:12px;cursor:pointer;background:var(--card2);transition:.2s}}
  .opt:hover{{border-color:var(--p2)}}
  .opt input{{appearance:none;width:20px;height:20px;border-radius:50%;border:2px solid #475569;display:grid;place-items:center;flex-shrink:0;cursor:pointer}}
  .opt input:checked{{border-color:var(--p2)}}.opt input:checked::after{{content:"";width:10px;height:10px;border-radius:50%;background:var(--p2)}}
  .opt:has(input:checked){{border-color:var(--p2);background:rgba(16,185,129,.1)}}
  .actions{{display:flex;gap:12px;margin-top:20px}}.actions .btn{{flex:1}}.actions .btn.ghost{{flex:0 0 auto}}
  .done-box{{text-align:center;padding:10px 0}}
  .check{{width:70px;height:70px;border-radius:50%;background:linear-gradient(180deg,var(--p1),var(--p2));display:grid;place-items:center;font-size:34px;margin:0 auto 14px;color:#03251a}}
  .contact-btns{{display:flex;gap:12px;justify-content:center;margin-top:20px;flex-wrap:wrap}}
  .contact-btns a{{display:inline-flex;align-items:center;gap:8px;padding:13px 28px;border-radius:12px;font-weight:800;color:#fff;font-family:'Cairo'}}
  .contact-btns svg{{width:20px;height:20px;fill:#fff}}
  .c-tg{{background:var(--tg);box-shadow:0 5px 0 #17769f}}.c-wa{{background:var(--wa);box-shadow:0 5px 0 #1a9e4b}}
  @media (max-width:900px){{.page{{grid-template-columns:1fr;gap:24px;padding:30px 18px}}.side h1{{font-size:32px}}.steps{{flex-direction:row}}.qcard{{padding:24px}}}}
</style>
<nav><div class="wrap">
  <a href="./" class="logo"><img src="../assets/blink-logo.png" alt="">Tap<span>top</span></a>
  <a href="./" class="country-pill"><img src="{FLAG.format(cc=cc)}" alt="">→ العودة</a>
</div></nav>

<main class="page">
  <aside class="side">
    <div class="eyebrow">Taptop {n}</div>
    <h1>خطوتك الأولى<br>كوكيل شحن.</h1>
    <p class="muted">أجب عن ثلاثة أسئلة سريعة، ثم تواصل معنا مباشرة عبر تيليجرام أو واتساب.</p>
    <ul class="steps">
      <li class="on" data-s="1"><span class="n">١</span><span>شروط الانضمام</span></li>
      <li data-s="2"><span class="n">٢</span><span>تواصل معنا</span></li>
    </ul>
  </aside>

  <section class="qcard" style="padding-bottom:30px">
    <div class="top"><span>طلب الانضمام إلى Taptop {n}</span><img src="{FLAG.format(cc=cc)}" alt="" style="width:34px;height:23px;border-radius:4px;object-fit:cover"></div>
    <div class="prog-label" id="progLabel">السؤال ١ من ٣</div>
    <div class="prog"><i class="on"></i><i></i><i></i></div>

    <div class="q show" data-q="age"><h3>هل تبلغ من العمر ١٨ عامًا أو أكثر؟</h3>
      <label class="opt"><input type="radio" name="age" value="نعم"> نعم</label>
      <label class="opt"><input type="radio" name="age" value="لا"> لا</label></div>
    <div class="q" data-q="phone"><h3>هل لديك هاتف ذكي متصل بالإنترنت؟</h3>
      <label class="opt"><input type="radio" name="phone" value="نعم"> نعم</label>
      <label class="opt"><input type="radio" name="phone" value="لا"> لا</label></div>
    <div class="q" data-q="hours"><h3>كم ساعة يمكنك العمل يوميًا؟</h3>
      <label class="opt"><input type="radio" name="hours" value="أقل من ساعتين"> أقل من ساعتين</label>
      <label class="opt"><input type="radio" name="hours" value="2–4 ساعات"> 2–4 ساعات</label>
      <label class="opt"><input type="radio" name="hours" value="أكثر من 4 ساعات"> أكثر من 4 ساعات</label></div>

    <div class="q" data-q="done"><div class="done-box"><div class="check">✓</div>
      <h3>رائع! أنت مؤهل للانضمام</h3>
      <p class="muted">تواصل معنا الآن وسيساعدك فريق Taptop {n} على تفعيل حسابك.</p>
      <div class="contact-btns">
        <a class="c-tg" data-tg id="tgBtn">{TG_SVG}تيليجرام</a>
        <a class="c-wa" data-wa id="waBtn">{WA_SVG}واتساب</a>
      </div></div></div>

    <div class="q" data-q="stop"><div class="done-box"><div style="font-size:54px">🙏</div><h3>شكرًا لاهتمامك</h3>
      <p class="muted">للأسف، يجب أن تستوفي هذا الشرط للانضمام.</p></div></div>

    <div class="actions" id="actions">
      <button class="btn ghost" id="prev" style="visibility:hidden">السابق</button>
      <button class="btn" id="next">التالي</button>
    </div>
  </section>
</main>

{scripts()}
<script>
(function(){{
  const $ = s => document.querySelector(s);
  const qs = [...document.querySelectorAll('.q[data-q]')].filter(q => !['done','stop'].includes(q.dataset.q));
  const ar = n => String(n).replace(/\\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]);
  const answers = {{}}; let i = 0, stopped = false;
  function side(s){{ document.querySelectorAll('.steps li').forEach(li => {{ const k=+li.dataset.s; li.classList.toggle('on',k===s); li.classList.toggle('done',k<s); }}); }}
  function showQ(k){{
    document.querySelectorAll('.q').forEach(q => q.classList.remove('show'));
    qs[k].classList.add('show'); side(1);
    document.querySelectorAll('.prog i').forEach((b,n) => b.classList.toggle('on', n<=k));
    $('#progLabel').textContent = 'السؤال ' + ar(k+1) + ' من ' + ar(qs.length);
    $('#next').style.display=''; $('#prev').style.visibility = k>0 ? 'visible' : 'hidden';
  }}
  function showEnd(name){{
    document.querySelectorAll('.q').forEach(q => q.classList.remove('show'));
    $('.q[data-q="'+name+'"]').classList.add('show');
    if (name==='done'){{
      $('#actions').style.display='none'; side(2);
      document.querySelectorAll('.prog i').forEach(b => b.classList.add('on'));
      $('#progLabel').textContent='تم ✓';
      const msg = 'مرحبًا، أريد الانضمام إلى Taptop {n} كوكيل شحن.\\nالعمر 18+: '+answers.age+'\\nهاتف ذكي: '+answers.phone+'\\nساعات العمل: '+answers.hours;
      const wa = $('#waBtn'); wa.href = wa.href + '?text=' + encodeURIComponent(msg);
    }} else {{ $('#next').style.display='none'; $('#prev').style.visibility='visible'; }}
  }}
  function next(){{
    const q = qs[i], c = q.querySelector('input:checked');
    if (!c) {{ q.querySelector('h3').animate([{{transform:'translateX(6px)'}},{{transform:'translateX(-6px)'}},{{transform:'none'}}],{{duration:250}}); return; }}
    answers[q.dataset.q] = c.value;
    if ((q.dataset.q==='age'||q.dataset.q==='phone') && c.value==='لا') {{ stopped=true; showEnd('stop'); return; }}
    if (i === qs.length-1) {{ showEnd('done'); return; }}
    i++; showQ(i);
  }}
  document.querySelectorAll('.opt input').forEach(r => r.addEventListener('change', () => setTimeout(next, 250)));
  $('#next').onclick = next;
  $('#prev').onclick = () => {{ if (stopped) {{ stopped=false; showQ(i); return; }} if (i>0) {{ i--; showQ(i); }} }};
}})();
</script>
</body>
</html>
"""


def main():
    (ROOT / "index.html").write_text(chooser(), encoding="utf-8")
    for cc in ORDER:
        d = ROOT / cc
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(landing(cc), encoding="utf-8")
        (d / "apply.html").write_text(apply_page(cc), encoding="utf-8")
    print("built:", ", ".join(ORDER))


if __name__ == "__main__":
    main()
