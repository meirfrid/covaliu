"""Generate the standalone presentation from the immutable family source."""
from pathlib import Path
from bs4 import BeautifulSoup
import json, html, re
root=Path(__file__).resolve().parent.parent
source=(root/'src/content/family-roots.html').read_text()
soup=BeautifulSoup(source,'html.parser')
escape=html.escape
people=[]
def person(id,name,branch,facts,parents=(),spouse='',sources=(),photo=None,status='מתועד',children=()):
    people.append(dict(id=id,name=name,branch=branch,facts=facts,parents=list(parents),spouse=spouse,sources=list(sources),photo=photo,status=status,children=list(children)))
person('sara','שרה מלכה קובליו לבית פוקר','פוקר',[['פטירה','26.2.2023 · ה׳ באדר תשפ״ג'],['קבורה','סגולה, פתח תקווה · חלקה חר, שורה ט'],['הורים','אברהם ואסתר עמליה פוקר']],['avraham','ester'],'eliezer',['s4','s7'],None,children=[])
person('eliezer','אליעזר קובליו','קובליו',[['פטירה','5.9.2018 · כ״ה באלול תשע״ח'],['קבורה','סגולה, פתח תקווה · חלקה חר, שורה ט'],['אב','לייב אריה קובליו'],['אם','פני (פאני) · לפי המידע המשפחתי; אינה מופיעה ברישום הקבורה']],['leib','fani'],'sara',['s5','s7','s8'])
person('avraham','אברהם פוקר','פוקר',[['לידה לפי עדות יונה','18.9.1910 · יאשי'],['שנת לידה בעדות דבורה','1907 · קיימת סתירה בין העדויות'],['עיסוק','סוחר'],['משפחה','נשוי לאסתר עמליה לבית ברגמן ואב לשלושה'],['פטירה לפי המצבה','3.7.1941 · ח׳ בתמוז תש״א'],['פטירה בדפי העד','יוני 1941 · שונה מהתאריך במצבה'],['כתובת בדף העד 1999','Costache Negri 64, יאשי'],['מקום המוות בעדויות','טרגו פרומוס / יאשי · מקום הקבורה אינו ידוע']],['yaakov','witta'],'ester',['s1','s2','s6','s10'],2,children=['sara','yona'])
person('ester','אסתר עמליה פוקר לבית ברגמן','פוקר',[['שם על המצבה','אסתר מליא'],['שם נוסף בעדות דבורה','אסתר מניה ברגמן'],['מקום לידה בדף 1955','הונגריה'],['פטירה לפי המצבה','19.1.1945 · ה׳ בשבט תש״ה'],['מקום','יאשי'],['אב לפי המצבה','מנחם זידא · הכתיב המדויק דורש בדיקה'],['אב בדף העד','כנראה מנדל זיידה · קריאת השם אינה ודאית']],['menachem'],'avraham',['s2','s3','s6','s10'],0,children=['sara','yona','tova'])
person('yaakov','יעקב פוקר','פוקר',[['לידה לפי אינדקס קראקוב','אוגוסט 1877 · יאשי'],['נישואין לפי האינדקס','2.7.1902 · לוויטה שנברג · רשומה 112'],['הורים','לא נמצאו במסמך הקיים']],[], 'witta',['s1','s10','v5'],2,children=['avraham','david','devora','margola','matzia'])
person('witta','ויטה לבית שיינבערג','פוקר',[['כתיבים במקורות','ויטה / וויטע / Witta Schonberg'],['לידה לפי האינדקס','6.6.1880 · קראקוב · רשומה 370'],['נישואין לפי האינדקס','2.7.1902 · ליעקב פוקר · רשומה 112'],['שם נעורים','שיינבערג · ברשומת ההנצחה של דוד נתן'],['אחים ואחיות לפי האינדקס','Liebe, Nechuma, Isak, Perel, Chaja, Reizel']],['anc-1','anc-11'],'yaakov',['s10','v5','v6'],status='זיהוי לפי אינדקס',children=['avraham','david','devora','margola','matzia'])
person('menachem','מנחם זידא','פוקר',[['קשר מתועד במצבה','אביה של אסתר מליא'],['כתיב השם','הכתיב המדויק דורש בדיקה'],['בדף העד 1955','כנראה מנדל זיידה · הזיהוי בין השמות אינו מאומת']],[], '',['s2','s3'],status='קריאת שם לבדיקה',children=['ester'])
person('leib','לייב אריה קובליו','קובליו',[['לידה על המצבה','1903'],['מקום על המצבה','רומן, רומניה'],['פטירה','13.12.1983 · ז׳ בטבת תשמ״ד'],['קבורה','נורדאו, כפר סבא · חלקה 16, שורה 12'],['אב ברישום הקבורה','שמואל']],['shmuel'],'fani',['s5','s8','s9'],children=['eliezer'])
person('fani','פני (פאני) קובליו לבית גוט','קובליו',[['לידה על המצבה','1906'],['פטירה','24.11.1990 · ז׳ בכסלו תשנ״א'],['קבורה','נורדאו, כפר סבא · חלקה 16, שורה 12'],['אב ברישום ובמצבה','יצחק'],['שם נעורים','גוט · לפי המידע המשפחתי'],['מקום לידה','אינו ידוע']],['itzhak'],'leib',['s5','s9'],children=['eliezer'])
person('shmuel','שמואל','קובליו',[['קשר','אביו של לייב אריה קובליו, ברישום הקבורה'],['פרטים נוספים','אינם ידועים במסמך הקיים']],[], '',['s8'],children=['leib'])
person('itzhak','יצחק','קובליו',[['קשר','אביה של פני, ברישום הקבורה ובמצבה'],['שם משפחה','אינו מופיע במצבה']],[], '',['s9'],children=['fani'])
person('yona','יונה ברקוביץ׳ לבית פוקר','פוקר',[['הורים','אברהם ואסתר עמליה פוקר'],['עדות על אמה','15.6.1955 · הזדהתה כבתה'],['עדות על אביה','22.6.1999 · הזדהתה כבתו']],['avraham','ester'],'',['s3','s6','s10'])
person('tova','טובה','פוקר',[['צילום משפחתי','מופיעה בכותרת הזיהוי ״אסתר עם בנותיה״; זהות כל אחת מהילדות לא נקבעה']],[], '',['photo-0'],0,status='זיהוי צילום לא מאומת')
person('david','דוד נתן פוקר','פוקר',[['הורים','יעקב וויטה'],['לידה בעדות דבורה','1905'],['לידה בעדות בנו','1908 · קיימת סתירה בין העדויות']],['yaakov','witta'],'',['s10'])
person('devora','דבורה פרוימוביץ','פוקר',[['קשר','אחותם של אברהם ודוד נתן פוקר'],['עדות','מסרה שני דפי עד וציינה בשניהם את ההורים יעקב וויטה']],['yaakov','witta'],'',['s10'])
person('margola','מרגולע סימא','פוקר',[['הורים ברשומת ההנצחה','יעקב וויטא לבית שיינבערג'],['מקור','ספר ערך ש״י; עמוד ההנצחה המקורי לא נבדק']],['yaakov','witta'],'',['s10'],status='רשומת הנצחה')
person('matzia','מאציע','פוקר',[['הורים ברשומת ההנצחה','יעקב וויטא לבית שיינבערג'],['מקור','ספר ערך ש״י; עמוד ההנצחה המקורי לא נבדק']],['yaakov','witta'],'',['s10'],status='רשומת הנצחה')
# Preserve every named ancestor and every date from the existing nested tree.
anc=soup.select_one('#v6 > ul.anc')
all_li=anc.find_all('li')
ids={id(li): ('avraham' if i==0 else 'yaakov' if i==1 else 'witta' if i==2 else f'anc-{i-2}') for i,li in enumerate(all_li)}
for li in all_li[3:]:
    name=li.find('b',recursive=False).get_text(' ',strip=True)
    span=li.find('span',recursive=False)
    detail=span.get_text(' ',strip=True) if span else ''
    ul=li.find('ul',recursive=False)
    parents=[ids[id(x)] for x in ul.find_all('li',recursive=False)] if ul else []
    parent_li=li.parent.parent
    children=[ids[id(parent_li)]] if id(parent_li) in ids else []
    person(ids[id(li)],name,'קראקוב',[['פרטים באינדקס',detail]],parents,'',['v6'],status='אינדקס · טרם אומת במקור',children=children)
# Resolve actual parent ids (never infer beyond the original tree).
wit_li=all_li[2];people[5]['parents']=[ids[id(x)] for x in wit_li.find('ul',recursive=False).find_all('li',recursive=False)]
byid={p['id']:p for p in people}
# Add explicit marriage dates from the source table.
for p in people:
    if p['name']=='Beinisch Schonberg': p['facts'].append(['נישואין באינדקס','1860 · ל־Tauba Sara Manne'])
    if p['name']=='Dawid Natan Schonberg': p['facts'].append(['נישואין באינדקס','1836 · ל־Ester Laja'])
imgs=soup.find_all('img')
photo_titles=['אסתר עם בנותיה','תצלום חתונה מהאלבום','יעקב ואברהם · צילום משפחתי','מצבת אברהם ואסתר ביאשי','דף העד על אסתר עמליה','דף העד על אברהם · עם דיוקן']
photo_notes=['זהות כל אחת מהילדות לא נקבעה; זיהוי הדמויות מבוסס על עדות משפחתית.','הזיהוי כאליעזר ושרה מלכה סביר בלבד ואינו מאומת בתצלום המסוים.','יעקב מימין ואברהם משמאל · לפי זיהוי משפחתי, לא אימות עצמאי.','אסתר מליא ואברהם פאקער · הכתיב המקורי נשמר במקור.','15.6.1955 · נמסר בידי יונה פוקר.','22.6.1999 · נמסר בידי יונה ברקוביץ׳ לבית פוקר.']
# Clean conversational attribution, retain factual evidence and all uncertainty.
clean={
's1':'<p>הוריו של אברהם רשומים בדף העד שבמקור 6. הקריאה בכתב היד אינה חד־משמעית; ההצלבה מופיעה במקור 10. בצילום המשפחתי: יעקב מימין ואברהם משמאל, לפי זיהוי משפחתי שאינו מאומת באופן עצמאי.</p>',
's4':'<p>ההספד המשפחתי מ־26.2.2023 מציין את אליעזר כבעלה של שרה. שרה מלכה היא בת אסתר מליא ובת אברהם, לפי הודעות המשפחה מ־20.2.2023 ומ־26.3.2023. בית העלמין הוא סגולה בפתח תקווה. השם עמליה מופיע לפי המידע המשפחתי בתעודת הנישואין; התעודה לא נבדקה.</p>',
's5':'<p>שם נעוריה של פאני הוא גוט בחולם, לפי המידע המשפחתי שנמסר ב־24.12.2026. לייב ופאני מופיעים כהורי אליעזר בהתכתבות המשפחתית. אליעזר מוזכר כבן אריה, ורישומי הקבורה (מקורות 7–8) מאשרים את השמות לייב אריה יחד. השיוך לרומן נשען על זיכרונות המשפחה ועל המצבה.</p>',
's2':'<p>הכתובת מזהה את אסתר מליא כבת מנחם זידא וכאשת אברהם פאקער. הכתיב המדויק של שם האב דורש בדיקה. לפי קריאת התאריכים, אברהם נהרג בח׳ בתמוז תש״א (3 ביולי 1941) ואסתר נפטרה בה׳ בשבט תש״ה (19 בינואר 1945). צילום המצבה שותף ב־24.12.2026.</p>'}
source_blocks=[]
for sid in ['s7','s8','s9','s1','s2','s3','s4','s5','s6','s10','s11','v5','v6']:
    node=BeautifulSoup(str(soup.find(id=sid)),'html.parser').find('article')
    title=node.find(['h2','b'],recursive=False).get_text(' ',strip=True)
    for x in node.find_all(['img','details']): x.decompose()
    if sid in clean:
        body=clean[sid]
    else:
        head=node.find(['h2','b'],recursive=False);head.decompose()
        if sid=='v6':
            node.find('ul',class_='anc').decompose()
            for p in node.find_all('p'):
                if 'יומן' in p.get_text() or 'כל שורה מוזחת' in p.get_text():p.decompose()
        body=node.decode_contents()
        body=body.replace('במפתח ספר קהילת רומן לא ראיתי Covaliu או Got','במפתח ספר קהילת רומן לא מופיעים Covaliu או Got')
    source_blocks.append(f'<details class="source-card" id="{sid}"><summary><span>{escape(title)}</span><span aria-hidden="true">＋</span></summary><div class="source-body">{body}</div></details>')
# Other historical and research material: retain separately, not in personal facts.
research=[]
for node in soup.find_all('article'):
    if node.get('id'):continue
    text=node.get_text(' ',strip=True)
    if 'יומן' in text or node.find('img'):continue
    copy=BeautifulSoup(str(node),'html.parser').find('article')
    title=copy.find(['h2','b'],recursive=False)
    if not title:continue
    label=title.get_text(' ',strip=True);title.decompose()
    body=copy.decode_contents()
    body=body.replace('במפתח ספר קהילת רומן לא ראיתי Covaliu או Got','במפתח ספר קהילת רומן לא מופיעים Covaliu או Got')
    research.append(f'<details class="source-card"><summary><span>{escape(label)}</span><span aria-hidden="true">＋</span></summary><div class="source-body">{body}</div></details>')
def card(pid):
    p=byid[pid];names={'sara':'שרה מלכה פוקר','ester':'אסתר עמליה ברגמן','fani':'פני (פאני) גוט'}
    name=names.get(pid,p['name'])
    f=p['facts'][0][1]
    subtitle={'sara':'26.2.2023 – ה׳ באדר תשפ״ג','eliezer':'5.9.2018 – כ״ה באלול תשע״ח','avraham':'יאשי · 1910 / 1907 – 1941','ester':'יאשי · נפטרה 1945','yaakov':'יאשי · יליד 1877 לפי אינדקס','witta':'קראקוב · ילידת 1880 לפי אינדקס','leib':'רומן · 1903–1983','fani':'1906–1990','shmuel':'אביו של לייב אריה','itzhak':'אביה של פני','menachem':'קריאת השם דורשת בדיקה'}.get(pid,f)
    icon=f'<span class="avatar" data-photo="{p["photo"]}"></span>' if p['photo'] is not None and pid in ['avraham','ester','yaakov'] else '<span class="avatar initial" aria-hidden="true">'+escape(name[0])+'</span>'
    flag='<span class="node-status">לפי אינדקס</span>' if pid in ['yaakov','witta'] else ''
    return f'<button class="person-node" data-person="{pid}">{icon}<span class="node-text"><b>{escape(name)}</b><small>{escape(subtitle)}</small>{flag}</span></button>'
# Smaller ancestor tree is nested to faithfully retain every parent edge.
def ancestor_list(li):
    pid=ids[id(li)];name=byid[pid]['name']
    ul=li.find('ul',recursive=False)
    nested='<ul>'+''.join(ancestor_list(x) for x in ul.find_all('li',recursive=False))+'</ul>' if ul else ''
    return f'<li><button data-person="{pid}">{escape(name)}<small>{escape(byid[pid]["facts"][0][1])}</small></button>{nested}</li>'
gallery=''.join(f'<button class="photo-card" id="photo-{i}" data-image="{i}"><span class="photo-frame"><img src="{x["src"]}" alt="{escape(photo_titles[i])}" width="700" height="800" loading="lazy" style="'+('transform:rotate(-90deg);width:72%;height:72%' if i==1 else '')+f'"></span><span class="photo-caption"><b>{escape(photo_titles[i])}</b><small>{escape(photo_notes[i])}</small></span></button>' for i,x in enumerate(imgs))
directory=''.join(f'<button class="directory-card" data-person="{p["id"]}" data-branch="{p["branch"]}" data-name="{escape(p["name"])}"><span class="avatar initial">{escape(p["name"][0])}</span><span><b>{escape(p["name"])}</b><small>{escape(p["branch"])} · {escape(p["facts"][0][1])}</small></span><span class="open-arrow" aria-hidden="true">←</span></button>' for p in people)
css=(root/'src/content/family-site.css').read_text()
js=(root/'src/content/family-site.js').read_text()
page=f'''<!doctype html><html dir="rtl" lang="he"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>שורשי משפחת קובליו ופוקר | עץ המשפחה</title><meta name="description" content="עץ משפחת קובליו ופוקר, כרטיסי בני המשפחה, תמונות ומקורות מתוך הארכיון המשפחתי."><meta property="og:title" content="שורשי משפחת קובליו ופוקר"><meta property="og:description" content="עץ המשפחה, האנשים והסיפורים שמחברים ביניהם · מתוך המקורות המשפחתיים"><meta property="og:type" content="website"><meta name="twitter:card" content="summary"><style>{css}</style></head><body>
<header class="site-header" id="top"><a href="#top" class="wordmark">שורשים<span>קובליו · פוקר</span></a><nav aria-label="ניווט ראשי"><a href="#family-tree" class="active">עץ המשפחה</a><a href="#people">בני המשפחה</a><a href="#photos">תמונות</a><a href="#sources">מקורות</a></nav><button class="print-button" onclick="window.print()">הדפסה <span aria-hidden="true">↗</span></button></header>
<main><section class="intro"><div class="eyebrow"><span></span> הארכיון המשפחתי · רומניה ופולין</div><h1>לכל שם יש סיפור.<br><em>לכולנו יש שורשים.</em></h1><p>שורשי משפחת קובליו ופוקר<br><span>שרה מלכה ואליעזר קובליו · הוריהם והדורות שקדמו להם</span></p><div class="intro-bottom"><a class="primary-link" href="#family-tree">לגלות את עץ המשפחה <span aria-hidden="true">↓</span></a><div class="places"><span>יאשי <small>Iași</small></span><i></i><span>רומן <small>Roman</small></span><i></i><span>קראקוב <small>Kraków</small></span></div></div><div class="intro-decoration" aria-hidden="true">✳</div></section>
<section id="family-tree" class="tree-section"><div class="section-heading"><div><div class="eyebrow">01 / הקשרים שמחברים בינינו</div><h2>עץ המשפחה</h2><p>לחצו על שם כדי לגלות את הפרטים והמקורות שלו.</p></div><a href="#v6" class="quiet-link">לענף האבות בקראקוב ←</a></div><div class="tree-topbar"><div class="tree-legend"><span><i class="solid-dot"></i> קשר מתועד</span><span><i class="dashed-dot"></i> מידע משפחתי / אינדקס</span></div><div class="zoom-tools"><button id="zoom-out" aria-label="הקטנת העץ">−</button><output id="zoom-label">100%</output><button id="zoom-in" aria-label="הגדלת העץ">＋</button><button id="zoom-reset" aria-label="איפוס העץ">↺</button></div></div><div class="tree-viewport" id="tree-viewport" aria-label="עץ משפחת קובליו ופוקר"><div class="tree-canvas" id="tree-canvas"><div class="branches"><div class="branch"><div class="branch-label">משפחת פוקר <span>יאשי · Iași</span></div><div class="generation grandparents"><div class="couple">{card('yaakov')}{card('witta')}</div><div class="single">{card('menachem')}</div></div><div class="tree-connectors"><span class="uncertain"></span><span></span></div><div class="generation parents">{card('avraham')}{card('ester')}</div><div class="join-line"></div><div class="root-person">{card('sara')}</div></div><div class="branch"><div class="branch-label">משפחת קובליו <span>רומן · Roman</span></div><div class="generation grandparents">{card('shmuel')}{card('itzhak')}</div><div class="tree-connectors"><span></span><span></span></div><div class="generation parents">{card('leib')}{card('fani')}</div><div class="join-line uncertain"></div><div class="root-person">{card('eliezer')}</div></div></div><div class="marriage-line"><span>שרה מלכה ואליעזר · בני זוג</span></div></div></div><div class="tree-footer"><span>אפשר לגרור את העץ ולהגדיל באמצעות גלילה או צביטה.</span><a href="#sources">המידע והוודאות לפי המקורות ↗</a></div></section>
<section id="people"><div class="section-heading"><div><div class="eyebrow">02 / האנשים שמאחורי השמות</div><h2>בני המשפחה</h2><p>כל הפרטים הקיימים, במקום אחד ומסודר לכל אדם.</p></div><span class="count-label">{len(people)} אנשים מתועדים במידע הקיים</span></div><div class="directory-toolbar"><div class="filter-buttons" aria-label="סינון לפי ענף"><button data-filter="all" aria-pressed="true">כולם</button><button data-filter="פוקר" aria-pressed="false">משפחת פוקר</button><button data-filter="קובליו" aria-pressed="false">משפחת קובליו</button><button data-filter="קראקוב" aria-pressed="false">ענף קראקוב</button></div><label class="search-field"><span aria-hidden="true">⌕</span><input id="person-search" type="search" placeholder="חיפוש בן משפחה…" aria-label="חיפוש בן משפחה"></label></div><div class="directory-grid">{directory}</div><p id="no-results" hidden>לא נמצאו אנשים המתאימים לחיפוש.</p></section>
<section id="photos"><div class="section-heading"><div><div class="eyebrow">03 / זיכרונות שנשארו</div><h2>האלבום המשפחתי</h2><p>התצלומים והמסמכים המקוריים · לחצו לצפייה בגודל מלא.</p></div><span class="count-label">6 פריטים מהארכיון</span></div><div class="photo-grid">{gallery}</div></section>
<section id="sources"><div class="section-heading"><div><div class="eyebrow">04 / הסיפור נשען על מקורות</div><h2>מסמכים ומקורות</h2><p>רישומי קבורה, דפי עד ואינדקסים · עם ההבחנה בין תיעוד לבין מידע שטרם אומת.</p></div></div><div class="evidence-note"><b>דיוק לפני הכול</b><p>תאריכים סותרים נשמרו זה לצד זה. ענף קראקוב מבוסס על אינדקסים ותעתיקים, ללא בדיקת צילומי הרשומות המקוריות; הקישור לוויטה עדיין דורש אימות. זיהוי משפחתי של צילום אינו מוצג כזיהוי ודאי.</p></div>{''.join(source_blocks)}</section>
<section id="v6" class="ancestors-section"><div class="section-heading"><div><div class="eyebrow">05 / הדורות שקדמו לנו</div><h2>ענף האבות בקראקוב</h2><p>הקשרים בדיוק כפי שהם מופיעים בעץ המקורי. כל הזחה מציגה את הורי האדם שמעליה.</p></div></div><div class="evidence-note"><b>ענף לפי אינדקס · לא מאומת בצילומי המקור</b><p>כל השרשרת תלויה בזיהוי ויטה. רשומות הלידה מ־1880 והנישואין מ־1902 עדיין נדרשות לאימות.</p></div><ul class="ancestor-tree">{ancestor_list(all_li[0])}</ul></section>
<section id="research"><div class="section-heading"><div><div class="eyebrow">06 / הפרטים שעדיין פתוחים</div><h2>רקע היסטורי והמשך המחקר</h2><p>חומר מתוך המסמך הקיים בלבד. כיווני החיפוש אינם הוכחה לקשר משפחתי.</p></div></div>{''.join(research)}</section>
<footer><a href="#top" class="wordmark">שורשים<span>משפחת קובליו ופוקר</span></a><p>מבוסס על הארכיון המשפחתי · המידע המקורי, בסדר חדש.</p><a href="#top">חזרה למעלה ↑</a></footer></main>
<dialog id="person-dialog" aria-labelledby="person-title"><div class="dialog-toolbar"><span>כרטיס בן משפחה</span><button data-close aria-label="סגירת כרטיס">✕</button></div><div id="person-content"></div></dialog><dialog id="image-dialog" aria-labelledby="image-title"><div class="dialog-toolbar"><h2 id="image-title"></h2><button data-close aria-label="סגירת תמונה">✕</button></div><img id="large-image" alt=""><p id="image-note"></p></dialog><script id="family-data" type="application/json">{json.dumps(people,ensure_ascii=False).replace('<','\\u003c')}</script><script>{js}</script></body></html>'''
# Avoid duplicate anchor ids for source 16 and the visible ancestor section.
page=page.replace('class="source-card" id="v6"','class="source-card" id="source-v6"')
(root/'src/content/family-site.html').write_text(page)
print(f'Generated {len(people)} people, {len(imgs)} original images; {len(page)} characters')
