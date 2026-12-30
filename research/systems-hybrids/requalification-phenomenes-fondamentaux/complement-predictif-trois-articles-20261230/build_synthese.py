from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from xml.sax.saxutils import escape

out=Path(__file__).parent
fonts='/usr/share/fonts/truetype/dejavu/'
for n,f in [('DV','DejaVuSans.ttf'),('DVB','DejaVuSans-Bold.ttf')]: pdfmetrics.registerFont(TTFont(n,fonts+f))
pdfmetrics.registerFontFamily('DV',normal='DV',bold='DVB')
ink=colors.HexColor('#17263A'); muted=colors.HexColor('#42536A'); accent=colors.HexColor('#325E80'); pale=colors.HexColor('#EAF1F6'); warm=colors.HexColor('#9C5C20')
styles={
 'k':ParagraphStyle('k',fontName='DVB',fontSize=9,leading=13,textColor=accent,spaceAfter=5),
 'title':ParagraphStyle('title',fontName='DVB',fontSize=24,leading=29,textColor=ink,spaceAfter=10),
 'sub':ParagraphStyle('sub',fontName='DV',fontSize=11,leading=15,textColor=muted,spaceAfter=10),
 'h':ParagraphStyle('h',fontName='DVB',fontSize=16,leading=20,textColor=ink,spaceAfter=8),
 'h2':ParagraphStyle('h2',fontName='DVB',fontSize=12,leading=16,textColor=accent,spaceBefore=7,spaceAfter=4),
 'body':ParagraphStyle('body',fontName='DV',fontSize=10.4,leading=14.1,textColor=ink,spaceAfter=6),
 'small':ParagraphStyle('small',fontName='DV',fontSize=9.2,leading=12.4,textColor=muted,spaceAfter=5),
 'metric':ParagraphStyle('metric',fontName='DVB',fontSize=13.2,leading=17,textColor=ink,spaceAfter=3),
}
P=lambda t,s='body':Paragraph(t,styles[s])
S=lambda n=3:Spacer(1,n*mm)
story=[]
def add(*ps): story.extend(ps)
def card(head,metric,body,test,guard):
 box=Table([[P(head,'h2')],[P(metric,'metric')],[P(body)],[P('<b>Comment le tester :</b> '+test,'small')],[P('<b>Limite :</b> '+guard,'small')]],colWidths=[170*mm])
 box.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),pale),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),2),('BOX',(0,0),(-1,-1),0.45,colors.HexColor('#CBD9E3'))]))
 add(KeepTogether([box,S(3)]))
def page(k,title,sub):
 add(P(k,'k'),P(title,'h'),P(sub,'sub'))

add(P('INVESTIGATION SCIENTIFIQUE   •   30 DÉCEMBRE 2026','k'),P('Ce que nos trois articles permettent d’anticiper','title'),P('Neuf prédictions majeures, leurs conditions et la manière de les contredire.','sub'),P('<b>Direction scientifique :</b> Ir Gilbert BEMWIZ','body'))
add(S(3),P('30 propositions examinées. 9 retenues.','h'))
add(P('Les trois manuscrits ont été relus et analysés indépendamment. Les trente fiches, leurs antériorités, objections, exemples, contre-exemples et protocoles sont conservées dans GitHub. Les valeurs de cette synthèse sont des calculs issus des modèles : aucune expérience physique n’a été réalisée.'))
for title,txt in [('M-SLAB','<b>Que faut-il se rappeler avant une demande future ?</b> Un réglage final simple peut exiger une mémoire historique beaucoup plus grande.'),('Dynamic Memory Frontier','<b>Comment répartir un signal dans un système qui oublie ?</b> L’organisation des voies d’écriture et l’horizon changent ce que l’on peut reconstruire.'),('Heterogeneous Memory Adaptation','<b>Faut-il déplacer une information entre des supports plus ou moins fiables ?</b> Le choix dépend des échéances et de la définition de la réussite.')]:
 add(P(title,'h2'),P(txt))
add(S(3),P('Ni loi universelle ni équivalence entre mémoires','h2'),P('Les trois articles distinguent ce qu’un système garde, comment il le garde et ce qu’on lui demande ensuite. Ce sont trois contrats mathématiques différents : une variance, un nombre de bits et une probabilité de réussite ne sont pas la même grandeur. La priorité scientifique internationale de chaque extension reste à établir.','body'))
add(PageBreak())
page('01   •   M-SLAB','Un réglage court peut cacher une longue histoire','Trois contrastes qui séparent l’information à conserver et la réponse finale.')
card('P1 / Deux tolérances, deux effets','Mα + β = 1','Dans le problème exact, α est l’augmentation normalisée de la tolérance des anciens contrôles, β celle du dernier. Au-dessous du seuil, il faut distinguer toutes les histoires ; à partir du seuil un témoin commun existe. Pour T=4, M=2596 : α=1/2596 ou β=1 (l’autre vaut zéro).','Calcul exact autour de la frontière, puis bandes sur écran. Un témoin commun certifié sous le seuil contredirait la conséquence.','Extension mathématique interne : sortie continue, construction spécifique. Pas de comparaison économique ou physique des marges.')
card('P2 / Le carnet des futures demandes','8 distinctions ou 64 ?','Si seules 8 demandes parmi 64 choix indépendants sont annoncées avant l’effacement, 8 bits historiques suffisent à cette famille. Si n’importe laquelle des 64 peut survenir seulement après, la garantie en requiert 64.','Jeu de 8 choix, menu de 3 indices : 256 historiques et 768 demandes autorisées. Vérifier tout encodage, sans archive cachée.','Le calcul et le menu ont aussi un coût. INDEX et compression conditionnelle sont classiques ; l’application reste spécialisée.')
card('P3 / Deux cadrans ne sont pas une mémoire illimitée','10 000 états < 16 384 histoires','Deux cadrans de 100 positions offrent 10 000 états distincts ; à 14 choix indépendants, 16 384 histoires sont possibles. Le support fermé de stockage ne garantit plus toutes les réponses, même si deux coordonnées décrivent la solution finale.','Simuler le stockage puis auditer tous les autres supports : caches, compteurs, accès extérieur, rémanence.','Le résultat final dispose d’une interface séparée. Une vraie machine n’a pas forcément seulement ces deux traces persistantes.')
add(P('Contrôle exécuté : frontière rationnelle, 680 témoins/14 960 contrôles dans le dossier, plus 624 témoins/10 400 contrôles BigInt de coordination, sans divergence. Pas de test physique.','small'))
add(PageBreak())
page('02   •   DYNAMIC MEMORY FRONTIER','La manière d’écrire change ce que l’on peut retrouver','Le score de rappel est une somme de fractions de variance reconstruite, pas un nombre de bits ou de joules.')
card('P4 / Quatre capteurs, une seule voie d’écriture','1,25 > 1,025','Si une voie fixe reçoit le signal et la contraction vérifiée satisfait s≤0,5, le modèle exige λ₂≤0,5λ₁. Un spectre (2 ; 1,3 ; 0,65 ; 0,29) mesuré avec erreur ≤0,05 viole cet impératif, même en tenant compte de l’incertitude.','Identifier une dynamique linéaire stationnaire, blanchir le bruit, borner la contraction et mesurer le spectre signal.','On exclut cette description, pas l’existence de mémoire ni le nombre réel de câbles. L’inégalité spectrale repose sur des outils connus.')
card('P5 / Oublier ou faire circuler ?','H=2 : 0,701 > 0,625     /     H=3 : 0,701 < 0,719','Deux cellules, même plafond Q≤1,5, même injection q≤0,75 et s=0,5. Chaîne ouverte meilleure pour les deux derniers signaux ; cycle meilleur quand on en demande trois. À l’horizon infini : cycle 0,833.','Simuler chaîne et cycle sous le même contrat bruit/injection ; estimer la reconstruction en changeant H. Le retard zéro est inclus.','L’optimum global H=3 à ces deux plafonds n’est pas établi. Le stockage réalisé diffère ; aucun gain énergétique n’est démontré.')
card('P6 / Deux modes réciproques ont une limite','Borne 0,833 contre optimum abstrait 0,971','Deux modes avec relaxation symétrique positive, facteurs entre 0,1 et √0,5, une voie et Q=2 : borne de rappel 0,832732. Une circulation abstraite peut atteindre 0,971429.','Comparer les modèles réciproque et cyclique ; vérifier propagation, bruit et covariance avant de comparer le score.','Un réseau passif réel n’implémente pas nécessairement la rotation. Contrôle physique classique, pas nouvelle thermodynamique.')
add(PageBreak())
page('03   •   HETEROGENEOUS MEMORY ADAPTATION','La fiabilité dépend aussi de l’instant et du critère','Deux signes binaires, une protection forte, flips symétriques indépendants, aucune erreur ou coût de changement dans le modèle.')
card('P7 / Deux échéances changent la bonne stratégie','74 % contre 71 % à poids égaux','Avec s=0,8 et r=0,2 par intervalle, protéger le signe 1 puis le signe 2 devient préférable à protéger toujours le 2 si le rapport des poids w₁/w₂ dépasse 0,8. Si ce rapport vaut 0,5, la rotation tombe à 68,67 % contre 74,67 % en fixe.','Comparer 11, 22, 12, 21 avec deux lectures distinctes ; vérifier le contraste autour du poids seuil.','La lecture ne doit ni modifier la mémoire ni exploiter une information ancienne. Aucun coût de transfert modélisé.')
card('P8 / Une moyenne ne garantit pas chaque cas','60 % / 70 % / 75 %','À échéance unique, s=0,8 et r=0,2 sur l’horizon : pire tâche en placement fixe 60 %, rotation 70 %, loterie fixe moyenne par tâche 75 % mais pire par configuration 60 %. Pour réussir les deux signes ensemble : fixe 54 %, rotation 49 %.','Comparer mêmes taux et états initiaux, enregistrer le label du placement puis calculer séparément les trois critères.','Changer de critère change la question. Ne pas confondre moyenne, minimum par configuration et réussite conjointe.')
card('P9 / L’ordre importe-t-il ?','58 % individuel ; 51,28 % pour la parité','Deux cellules bistables, s=0,8/r=0,2 par demi-horizon. Inverser l’ordre des protections à durées égales laisse ici exactement le même canal terminal.','Calibrer les taux, contrôler indépendance, symétrie, perturbation de commutation ; comparer séquences à durées égales avec marge d’équivalence fixée.','La loi exponentielle peut être classique et valide localement sans justifier le contrat entier. L’ordre peut compter quand la protection change le mécanisme.')
add(PageBreak())
page('04   •   COMPARAISON ET SUITES','Qu’est-ce qui a réellement de la valeur ?','La priorité scientifique n’est pas une compétition de slogans : elle dépend d’une comparaison au meilleur savoir disponible.')
add(P('Résultat le plus intéressant de cette prolongation','h2'),P('La frontière asymétrique M-SLAB donne une extension exacte de la famille étudiée. Une vérification humaine indépendante des preuves et des antériorités spécifiques est nécessaire avant une revendication de nouveauté internationale.'))
add(P('Les premiers essais à privilégier','h2'),P('<b>1.</b> Contrôle rationnel M-SLAB autour du seuil. <b>2.</b> Banc linéaire computationnel pour les deux horizons de mémoire et le diagnostic spectral. <b>3.</b> Simulateur HMA : tester le rapport de poids et les critères concurrents. Un dispositif physique civil n’est envisagé qu’après vérification de sa correspondance au modèle et de ses coûts réels.'))
add(P('Que ferait-on d’une observation contraire ?','h2'),P('Pour une conséquence mathématique, vérifier les hypothèses, les inégalités et l’oracle exact. Pour une transposition, revoir d’abord la validité du modèle, l’incertitude ou les mécanismes omis. Ne pas transformer une discordance physique en réfutation automatique du théorème.'))
add(P('Patrimoine scientifique complet','h2'))
for label,url in [ ('M-SLAB – dix fiches et trois protocoles','https://github.com/Gilbert243/AgencityLab/blob/ddd5eb6dd25f32a9fa915ffd2b548bf1439f7831/research/systems-hybrids/requalification-phenomenes-fondamentaux/recherche-contributions-originales/qualification-m-slab/complement-predictif-20261230/README.md'),('Dynamic Memory Frontier – dix fiches','https://github.com/Gilbert243/AgencityLab/blob/5a811954b544f4d063a45ee7a86b44dad64a7531/research/systems-hybrids/organisation-memoire-physique/complement-predictif/dynamic-memory-frontier/README.md'),('Heterogeneous Memory Adaptation – dix fiches','https://github.com/Gilbert243/AgencityLab/blob/5a811954b544f4d063a45ee7a86b44dad64a7531/research/systems-hybrids/organisation-memoire-physique/complement-predictif-heterogeneous-20261230/README.md')]:
 add(P(f'<link href="{escape(url)}" color="#325E80"><u>{label}</u></link>','body'))
add(P('Les 21 autres pistes, y compris les impossibilités, résultats classiques, analogies non qualifiées et échecs de transposition, restent dans les dossiers. Les références scientifiques et leurs niveaux réels de consultation y sont documentés. Aucun manuscrit ni résultat historique modifié ; aucune publication externe.','small'))

def decorate(canvas,doc):
 canvas.saveState();w,h=A4
 canvas.setStrokeColor(colors.HexColor('#CED9E1'));canvas.line(20*mm,h-15*mm,w-20*mm,h-15*mm)
 canvas.setFont('DV',8);canvas.setFillColor(muted);canvas.drawString(20*mm,h-11*mm,'PORTÉE PRÉDICTIVE   |   GILBERT BEMWIZ')
 canvas.drawRightString(w-20*mm,12*mm,str(doc.page));canvas.drawString(20*mm,12*mm,'Synthèse scientifique • 30 décembre 2026');canvas.restoreState()
doc=SimpleDocTemplate(str(out/'Synthese_Predictions_3_Articles.pdf'),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=20*mm,bottomMargin=20*mm,title='Ce que nos trois articles permettent d’anticiper',author='Gilbert Bemwiz – direction scientifique',subject='Synthèse des prédictions candidates, limites et protocoles')
doc.build(story,onFirstPage=decorate,onLaterPages=decorate)
