
notes = [12, 9, 15, 8, 17, 13, 19, 10]
nb_notes = len(notes)
if not notes:
    print("Aucune note à traiter.")
    exit()
    
total = 0
for note in notes:
    total += note
moyenne = total / nb_notes
print(f"Moyenne : {moyenne:.2f}")

notes_bonus = [min(note + 1, 20) for note in notes]
print(f"Notes après bonus : {notes_bonus}")

seuil = 12
notes_valides = [note for note in notes_bonus if note >= seuil]
print(f"Notes >= {seuil} : {notes_valides}")
moyenne_initiale = sum(notes) / nb_notes
moyenne_bonus = sum(notes_bonus) / len(notes_bonus)

NOTES_MAX_ORIGINAL = 20
FACTOR = 100 / NOTES_MAX_ORIGINAL
notes_normalisees = [round(note * FACTOR, 2) for note in notes_bonus]
moyenne_normalisee = sum(notes_normalisees) / nb_notes
SEUIL_VALIDATION = 60 
SEUIL_RATTRAPAGE = 50 

validation = []
rattrapage = []
echec = []

for note in notes_normalisees:
    if note >= SEUIL_VALIDATION:
        validation.append(note)
    elif note >= SEUIL_RATTRAPAGE:
        rattrapage.append(note)
    else:
        echec.append(note)
top_3_notes = sorted(notes_bonus, reverse=True)[:3]
lignes = []
lignes.append(f"=== Rapport des notes ===")
lignes.append(f"Nombre d'étudiants : {nb_notes}")
lignes.append(f"Notes originales : {notes}")
lignes.append(f"Notes après bonus : {notes_bonus}")
lignes.append(f"Moyenne initiale : {moyenne_initiale:.2f}")
lignes.append(f"Moyenne après bonus : {moyenne_bonus:.2f}")
lignes.append(f"Notes >= {seuil} (validées) : {len(notes_valides)} étudiants")
lignes.append(f"Moyenne normalisée (sur 100) : {moyenne_normalisee:.2f}")
lignes.append(f"Top 3 des notes (après bonus) : {top_3_notes}")
lignes.append(f"")
lignes.append(f"--- Classification des notes (normalisées sur 100) ---")
lignes.append(f"Validation (>= {SEUIL_VALIDATION}) : {len(validation)} étudiants")
lignes.append(f"Rattrapage (>= {SEUIL_RATTRAPAGE}) : {len(rattrapage)} étudiants")
lignes.append(f"Échec (< {SEUIL_RATTRAPAGE}) : {len(echec)} étudiants")
lignes.append(f"")
lignes.append(f"--- Détails par étudiant ---")

for index, note in enumerate(notes_bonus, start=1):
    note_originale = notes[index - 1]
    note_normalisee = notes_normalisees[index - 1]
    
    categorie = ""
    if note_normalisee >= SEUIL_VALIDATION:
        categorie = "Validation"
    elif note_normalisee >= SEUIL_RATTRAPAGE:
        categorie = "Rattrapage"
    else:
        categorie = "Échec"

    lignes.append(f"Étudiant {index:02d} - Note initiale: {note_originale:.2f}, Après bonus: {note:.2f}, Normalisée (100): {note_normalisee:.2f} ({categorie})")

report = "\n".join(lignes)
print("\n" + report)

with open("rapport_notes.txt", "w", encoding="utf-8") as f:
    f.write(report)