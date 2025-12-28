import os
import re

CARTELLA = r"C:/TEMP/2024"

MESI = {
    "gennaio": "01",
    "febbraio": "02",
    "marzo": "03",
    "aprile": "04",
    "maggio": "05",
    "giugno": "06",
    "luglio": "07",
    "agosto": "08",
    "settembre": "09",
    "ottobre": "10",
    "novembre": "11",
    "dicembre": "12",
}

ESTENSIONI_VALIDE = (".docx", ".pdf")

rinominati = []
saltati = []

for filename in os.listdir(CARTELLA):
    if not filename.lower().endswith(ESTENSIONI_VALIDE):
        continue

    percorso_originale = os.path.join(CARTELLA, filename)
    nome_base, estensione = os.path.splitext(filename)

    match = re.search(
        r"(\d{1,2})\s+([A-Za-zàèéìòù]+)\s+(\d{4})\s*-\s*(.+)",
        nome_base,
        re.IGNORECASE
    )

    if not match:
        saltati.append((filename, "Formato data non riconosciuto"))
        continue

    giorno_raw, mese_raw, anno_raw, titolo_raw = match.groups()

    # Giorno
    try:
        giorno = int(giorno_raw)
        if not (1 <= giorno <= 31):
            raise ValueError
        giorno = f"{giorno:02d}"
    except ValueError:
        saltati.append((filename, f"Giorno non valido: {giorno_raw}"))
        continue

    # Mese
    mese_key = mese_raw.lower()
    if mese_key not in MESI:
        saltati.append((filename, f"Mese non riconosciuto: {mese_raw}"))
        continue
    mese = MESI[mese_key]

    # Anno
    try:
        anno = int(anno_raw)
        if not (1900 <= anno <= 2100):
            raise ValueError
        anno = str(anno)
    except ValueError:
        saltati.append((filename, f"Anno non valido: {anno_raw}"))
        continue

    titolo = titolo_raw.strip()
    nuovo_nome = f"{anno}{mese}{giorno} - {titolo}{estensione}"
    percorso_nuovo = os.path.join(CARTELLA, nuovo_nome)

    if percorso_originale == percorso_nuovo:
        saltati.append((filename, "Nome già conforme"))
        continue

    try:
        os.rename(percorso_originale, percorso_nuovo)
        rinominati.append((filename, nuovo_nome))
    except Exception as e:
        saltati.append((filename, f"Errore rinomina: {e}"))

# REPORT
print("\n=== RINOMINA COMPLETATA ===\n")

print(f"File rinominati: {len(rinominati)}")
for old, new in rinominati:
    print(f"✔ {old}  →  {new}")

print("\nFile saltati:", len(saltati))
for name, reason in saltati:
    print(f"✘ {name}  ({reason})")
