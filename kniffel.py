# Kniffel

import random
wuerfel = [0,1,2,3,4]
punktenamen = ["Einsen", "Zweien", "Dreien", "Vieren", "Fünfen", "Sechsen", "Dreierpasch", "Viererpasch", "Full House", "Kleine Straße", "Große Straße", "Kniffel", "Chance"]
punkte = [''] * len(punktenamen)


def wuerfel_wuerfeln(wuerfel_nummern:str):
	for i in wuerfel_nummern:
		index = int(i) - 1
		wuerfel[index] = random.randint(1,6)
		
def wuerfel_anzeigen():
	print('_________________________')
	for i in range(len(wuerfel)):
		print(f'{i+1}. {wuerfel[i]}')
	print('_________________________')
	

def nochmal_wuerfeln_fragen():
	antwort = input("Möchtest du nochmal würfeln? (j/n) ")
	if antwort == 'n' or antwort == 'N':
		return False
	else:
		return True
	
def in_zahlenfeld_eintragen(zahl):
	punkte_anzahl = 0
	for w in wuerfel:
		if w == zahl:
			punkte_anzahl += w
	punkte[zahl-1] = punkte_anzahl

def dreier_vierer_pasch(feld, pasch):
	vorkommen_liste = [0,0,0,0,0,0]
	for w in wuerfel:
		vorkommen_liste[w-1] += 1
		print(vorkommen_liste)
	if pasch in vorkommen_liste:
		punkte[feld-1] = sum(wuerfel)
	else:
		punkte[feld-1] = 0

def full_house(feld):
	vorkommen_liste = [0,0,0,0,0,0]
	for w in wuerfel:
		vorkommen_liste[w-1] += 1
		print(vorkommen_liste)
	if 3 in vorkommen_liste and 2 in vorkommen_liste:
		punkte[feld-1] = 25
	else:
		punkte[feld-1] = 0

def grosse_strasse_eintragen(feld):
    pass
 
def kleine_strasse_eintragen(feld):
    pass

def kniffel(feld):
	pass

def chance(feld):
	punkte[feld-1] = sum(wuerfel)

def punkte_eintragen():
	feld = int(input('Wo möchtest du Punkte eintragen (Kategorienummer eingeben): '))
	if punkte[feld-1] == '':
		if 1 <= feld <= 6:
			in_zahlenfeld_eintragen(feld)
		elif feld == 7:
			dreier_vierer_pasch(feld, 3)
		elif feld == 8:
			dreier_vierer_pasch(feld, 4)
		elif feld == 9:
			full_house(feld)
		elif feld == 10:
			kleine_strasse_eintragen(feld)
		elif feld == 11:
			grosse_strasse_eintragen(feld)
		elif feld == 12:
			kniffel(feld)
		elif feld == 13:
			chance(feld)
	else:
		print('Du hast ein Feld gewählt, in dem bereits Punkte eingetragen sind')
		punkte_eintragen()

def punktetabelle_anzeigen():
	print('_________________________')
	for i in range(len(punkte)):
		print(f'{i+1}.{punktenamen[i]}\t{punkte[i]}')
	print('_________________________')


for zug in range(len(punktenamen)):
	wuerfel_wuerfeln("12345")
	wuerfel_anzeigen()
	for i in range(2):
		nochmal_wuerfeln = nochmal_wuerfeln_fragen()
		if nochmal_wuerfeln:
			wuerfel_zum_wuerfeln = input("Gib die Nummern der Würfel an, die du neu würfeln möchtest (ohne Leerzeichen): ")
			wuerfel_wuerfeln(wuerfel_zum_wuerfeln)
			wuerfel_anzeigen()
		else:
			break
	punktetabelle_anzeigen()
	punkte_eintragen()
	punktetabelle_anzeigen()
print(f"Deine Punkte sind {punkte}")