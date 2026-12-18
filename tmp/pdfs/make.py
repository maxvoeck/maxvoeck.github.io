from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
for f,s in [('A',''),('B',' Bold')]:fm.registerFont(TTFont(f,'/System/Library/Fonts/Supplemental/Arial'+s+'.ttf'))
ink='#162E45'; teal='#006761'; gray='#506578'; light='#B5C7CF'; blue='#234E99'
def t(x,y,s,n=11,b=False,k=ink,a='left'):
 f='B' if b else 'A'
 if a=='left' and x+fm.stringWidth(s,f,n)>553:print('wide',s)
 c.setFont(f,n);c.setFillColor(C(k));getattr(c,{'left':'drawString','right':'drawRightString','mid':'drawCentredString'}[a])(x,842-y,s)
def line(x,y,u,v,k=light,w=.6):
 c.setStrokeColor(C(k));c.setLineWidth(w);c.line(x,842-y,u,842-v)
def page(i,title,part):
 if i>1:c.showPage()
 t(45,46,'VWL    /    1. SEMESTER     •     FSP-TRAINING',10,1,teal)
 t(550,46,'MUSTERLÖSUNG' if sol else 'PROBEKLAUSUR     /     B1',10,1,teal,'right')
 line(45,58,550,58,teal,1.4)
 t(45,94,title,23,1);t(45,118,part,11,1,gray)
 line(45,796,550,796);t(45,815,'Volkswirtschaftslehre     /     '+('Lösungen und Bewertung' if sol else '90 Minuten     •     90 Punkte'),9,0,gray);t(550,815,f'{i}   /   5',9,1,gray,'right')
def q(y,id,p,*ss):
 t(45,y,id,12,1,teal);t(550,y,str(p)+' P.',11,1,teal,'right')
 for j,s in enumerate(ss):
  if fm.stringWidth(s,'A',11)>427:print('long',s)
  t(80,y+j*17,s)
def ans(y,n,*ss):
 if sol:
  for j,s in enumerate(ss):t(80,y+20*j,s,11,0,teal)
 else:
  for j in range(n):line(80,y+23*j,550,y+23*j)
def table(y,rows,widths,h=27):
 for i,row in enumerate(rows):
  x=45
  if i==0 or i%2==0:
   c.setFillColor(C('#E1F0EF' if not i else '#F2F6F8'));c.rect(x,842-y-h,505,h,fill=1,stroke=0)
  for j,(s,w) in enumerate(zip(row,widths)):
   t(x+w/2,y+h/2+4,str(s),10.5,i==0,teal if not i else ink,'mid');x+=w
  y+=h;line(45,y,550,y)
def graph(y,m):
 x=100;dx=34;dy=30;nx=12;ny=6 if m else 8
 t(x,y-ny*dy-12,'Preis in € pro Brot' if m else 'Hefte (y)',10,1)
 for i in range(nx+1):
  a=x+i*dx;line(a,y,a,y-ny*dy,light if i else ink);t(a,y+15,str(i*10 if m else i),9,0,gray,'mid')
 for i in range(ny+1):
  b=y-i*dy;line(x,b,x+nx*dx,b,light if i else ink);t(x-10,b+3,str(i),9,0,gray,'right')
 t(508,y+33,'Menge in Broten pro Tag' if m else 'Stifte (x)',10,1,ink,'right')
 if sol:
  def seg(a,b,d,e,k):
   line(x+a*dx,y-b*dy,x+d*dx,y-e*dy,k,2)
  if m:
   seg(0,0,12,6,teal);seg(0,6,12,0,blue);seg(2,6,12,1,'#983D17')
   for a,b,s,k in [(10,5,'A',teal),(1,5.5,'N',blue),(3,5.5,'N neu','#983D17'),(6,3,'G',ink),(7,3.5,'G neu',ink)]:
    c.setFillColor(C(k));c.circle(x+a*dx,y-b*dy,3,fill=1,stroke=0);t(x+a*dx+(6 if s!="G neu" else -14),y-b*dy-(6 if s!="G neu" else 20),s,10,1,k)
  else:
   seg(0,6,12,0,teal);seg(0,6,6,0,blue);t(286,y-102,'B1',10,1,teal);t(176,y-115,'B2',10,1,blue)
   for a,b,s in [(4,4,'K'),(6,2,'L'),(8,3,'M')]:
    c.setFillColor(C(ink));c.circle(x+a*dx,y-b*dy,3,fill=1,stroke=0);t(x+a*dx+6,y-b*dy-6,s,10,1)
for sol in [False,True]:
 name='VWL-Loesungen' if sol else 'VWL-Probeklausur'
 c=Canvas('output/pdf/'+name+'.pdf',pagesize=A4);c.setTitle(name+' | 1. Semester')
 page(1,'Marktgleichgewicht','Teil 1 von 3     /     Seiten 1 und 2     /     35 Minuten     /     35 Punkte')
 if not sol:
  t(45,154,'Name');line(80,156,345,156);t(365,154,'Datum');line(405,156,550,156)
  t(45,185,'Bearbeiten Sie alle Aufgaben. Schreiben Sie bei Rechnungen den Rechenweg auf.')
  t(45,203,'Sie dürfen ein Lineal und einen einfachen Taschenrechner benutzen.')
 else:
  t(45,154,'So prüfen Sie Ihre Antworten',13,1)
  t(45,181,'Die Zahlen in Klammern zeigen die Punkte für einzelne Schritte.')
  t(45,201,'Andere Formulierungen mit der gleichen Bedeutung sind auch richtig.')
 t(45,242,'Brot auf dem Wochenmarkt',15,1)
 t(45,267,'Auf dem Markt verkaufen viele Bäckereien Brot. Alle Brote sind gleich groß.')
 t(45,285,'Der Preis p gilt für ein Brot. Die Menge x zeigt die Zahl der Brote pro Tag.')
 t(45,317,'Nachfrage     xN = 120 − 20 · p',12,1,teal);t(320,317,'Angebot     xA = 20 · p',12,1,teal)
 q(357,'1a',6,'Ergänzen Sie die Tabelle. Nutzen Sie die beiden Formeln.')
 table(373,[['Preis p in €','Nachfrage xN in Broten','Angebot xA in Broten']]+[[i,120-20*i if sol else '',20*i if sol else ''] for i in range(1,6)],[115,195,195])
 if sol:t(45,554,'Je Wert 0,5 Punkte. Für den richtigen Rechenweg gibt es 1 Punkt. Beispiel bei 1 €: 120 − 20 · 1 = 100.',10,0,teal)
 q(590,'1b',7,'Berechnen Sie den Gleichgewichtspreis und die Gleichgewichtsmenge.','Erklären Sie in einem Satz, warum der Markt hier im Gleichgewicht ist.')
 ans(641,6,'Im Gleichgewicht gilt xN = xA. (1)','120 − 20 · p = 20 · p   (1)','120 = 40 · p   (1)     Also ist p = 3 € pro Brot. (1)','xA = 20 · 3 = 60 Brote pro Tag. (2)','Die Kunden wollen genau so viele Brote kaufen, wie die Bäckereien anbieten. (1)')
 page(2,'Wie ändert sich der Preis?','Teil 1     /     Nutzen Sie die Formeln und die Tabelle von Seite 1.')
 q(155,'1c',6,'Zeichnen Sie Angebot (A) und Nachfrage (N) als Geraden ein.','Beschriften Sie beide Geraden. Markieren Sie das Gleichgewicht G.')
 graph(410,True)
 if sol:t(45,464,'A und N je 2 Punkte, Beschriftung und G je 1 Punkt. Die braune Gerade gehört zu 1e.',10,0,teal)
 q(495,'1d',8,'Prüfen Sie die Preise 2 € und 4 €. Was ist jeweils größer, Angebot oder Nachfrage?','Berechnen Sie den Unterschied. Wie wird sich der Preis wahrscheinlich ändern?')
 ans(544,4,'Bei 2 € ist die Nachfrage größer. (1) Es fehlen 80 − 40 = 40 Brote. (2)','Der Preis steigt wahrscheinlich. (1)','Bei 4 € ist das Angebot größer. (1) Es bleiben 80 − 40 = 40 Brote übrig. (2)','Der Preis sinkt wahrscheinlich. (1)')
 q(651,'1e',8,'Ein Fest beginnt. Bei jedem Preis wollen die Kunden 20 Brote mehr kaufen.','Das Angebot bleibt gleich. Schreiben Sie die neue Nachfrageformel auf.','Zeichnen Sie die neue Gerade ein. Berechnen Sie den neuen Preis und die','neue Menge im Gleichgewicht.')
 ans(731,3,'xN neu = 140 − 20 · p   (2)     Die Gerade verschiebt sich um 20 Brote nach rechts. (2)','140 − 20 · p = 20 · p. Also gilt 140 = 40 · p und p = 3,50 €. (2)','xA = 20 · 3,50 = 70 Brote pro Tag. (2)')
 page(3,'Budgetgerade','Teil 2 von 3     /     Seiten 3 und 4     /     30 Minuten     /     30 Punkte')
 t(45,157,'Mina hat 24 € für Stifte und Hefte. Ein Stift kostet 2 €. Ein Heft kostet 4 €.')
 t(45,176,'x ist die Anzahl der Stifte. y ist die Anzahl der Hefte.')
 q(215,'2a',6,'Wie viele Stifte kann Mina kaufen, wenn sie nur Stifte kauft? Wie viele Hefte','kann sie kaufen, wenn sie nur Hefte kauft? Stellen Sie die Gleichung der','Budgetgeraden auf.')
 ans(282,3,'Nur Stifte ergeben 24 € ÷ 2 € = 12 Stifte. (2)','Nur Hefte ergeben 24 € ÷ 4 € = 6 Hefte. (2)','Wenn Mina alles ausgibt, gilt 2 · x + 4 · y = 24. (2)')
 q(374,'2b',5,'Zeichnen Sie die Budgetgerade B1. Markieren Sie beide Punkte auf den Achsen.','Zeichnen Sie auch die drei Punkte K, L und M von Seite 4 ein.')
 graph(684,False)
 if sol:t(45,752,'Achsenpunkte und Gerade zusammen 2 Punkte. K, L und M je 1 Punkt. B2 gehört zu 2d.',10,0,teal)
 else:t(45,752,'Nutzen Sie dieses Diagramm auch für Aufgabe 2d.',10,1,gray)
 page(4,'Was kann Mina kaufen?','Teil 2     /     Mina hat weiterhin 24 €.')
 q(154,'2c',9,'Berechnen Sie für jede Zeile die Kosten. Ein Stift kostet 2 €, ein Heft 4 €.','Liegt der Punkt auf, unter oder über der Budgetgeraden B1? Schreiben Sie','auch, wie viel Geld übrig bleibt oder fehlt.')
 table(211,[['Punkt','Stifte','Hefte','Kosten','Lage zu B1','Geld']]+[[a,b,d]+(r if sol else ['','','']) for a,b,d,r in [('K',4,4,['24 €','auf','0 €']),('L',6,2,['20 €','unter','4 € übrig']),('M',8,3,['28 €','über','4 € fehlen'])]],[65,65,65,90,100,120],33)
 ans(378,3,'K     4 · 2 € + 4 · 4 € = 24 €. Mina gibt genau 24 € aus.','L     6 · 2 € + 2 · 4 € = 20 €. Sie hat noch 24 € − 20 € = 4 €.','M    8 · 2 € + 3 · 4 € = 28 €. Ihr fehlen 28 € − 24 € = 4 €.','Pro Zeile gibt es je 1 Punkt für Kosten, Lage und Geld.')
 q(486,'2d',6,'Jetzt kostet ein Stift 4 €. Der Preis für ein Heft bleibt gleich.','Stellen Sie die neue Gleichung auf. Berechnen Sie beide Achsenpunkte.','Zeichnen Sie die neue Budgetgerade B2 in das Diagramm auf Seite 3.')
 ans(555,4,'4 · x + 4 · y = 24   (2)','Nur Stifte ergeben 24 ÷ 4 = 6. Der Punkt ist (6 | 0). (1)','Nur Hefte ergeben 24 ÷ 4 = 6. Der Punkt ist (0 | 6). (1)','B2 verbindet diese beiden Punkte. (2)')
 q(672,'2e',4,'Mina gibt immer genau 24 € aus. Auf wie viele Stifte muss sie für ein Heft','mehr verzichten? Erklären Sie das für den alten und den neuen Stiftpreis.')
 ans(725,3,'Vorher kostete ein Heft so viel wie zwei Stifte. 4 € ÷ 2 € = 2 Stifte. (2)','Jetzt kostet ein Heft so viel wie ein Stift. 4 € ÷ 4 € = 1 Stift. (2)')
 page(5,'Marktformen','Teil 3 von 3     /     25 Minuten     /     25 Punkte')
 q(154,'3a',9,'Auf jedem Markt gibt es viele Käufer. Welche Marktform passt zu jedem Fall?','Wählen Sie zwischen Monopol, Oligopol und Polypol. Begründen Sie Ihre Wahl.')
 for i,(s,r) in enumerate([
 ('A    Auf einer Insel bietet nur eine Firma Fahrten zum Festland an.','Monopol. Nur eine Firma bietet die Fahrten an.'),
 ('B    Drei große Firmen verkaufen den gesamten Zement in einer Region.','Oligopol. Es gibt nur wenige Anbieter, nämlich drei Firmen.'),
 ('C    Auf einem Markt verkaufen 60 kleine Betriebe die gleiche Sorte Äpfel.','Polypol. Es gibt viele kleine Anbieter und viele Käufer.')]):
  y=211+i*82;t(45,y,s,11,1);ans(y+28,2,r+' (1 für den Begriff, 2 für die Begründung)' if i==0 else r+' (3)')
 q(464,'3b',8,'Ein Apfelverkäufer aus Fall C erhöht seinen Preis. Die anderen Preise bleiben','gleich. Wie reagieren die Käufer wahrscheinlich? Vergleichen Sie das mit einer','Preiserhöhung in Fall A. Kann die Firma dort jeden Preis verlangen und dabei','gleich viele Fahrkarten verkaufen? Begründen Sie Ihre Antwort.')
 ans(550,4,'Viele Kunden kaufen die Äpfel bei anderen Betrieben. (2) Dort bekommen sie','die gleiche Sorte günstiger. (2) Auf der Insel gibt es keine andere Firma für die','Fahrt. Die Firma hat deshalb mehr Spielraum beim Preis. (2) Trotzdem können','bei hohen Preisen einige Kunden zu Hause bleiben. Dann sinkt der Verkauf. (2)')
 q(664,'3c',8,'Eine der drei Firmen aus Fall B senkt ihren Preis. Nennen Sie zwei mögliche','Reaktionen der anderen Firmen. Erklären Sie jeweils, was die Firmen damit','erreichen wollen.')
 ans(730,3,'Sie können ebenfalls den Preis senken. (2) So wollen sie ihre Kunden behalten. (2)','Sie können schneller liefern. (2) So wollen sie Kunden gewinnen, die den Zement','dringend brauchen. (2)')
 c.save()
