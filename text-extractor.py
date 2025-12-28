import os
import re
import json
from docx import Document

# 📁 CARTELLA CON I FILE DOCX
CARTELLA_DOCX = r"G:/.shortcut-targets-by-id/1GNAT_CqXPV1Tv0NFVj9tgSqMvpwQTK8j/Animazione Liturgica/2020"

# 📄 ESTENSIONI DA PROCESSARE
ESTENSIONE = ".docx"

def estrai_data_e_celebrazione(nome_file):
    """
    Da '20201101 - Tutti i Santi.docx'
    ritorna:
    - data ISO: 2020-11-01
    - celebrazione: Tutti i Santi
    """
    base = os.path.splitext(nome_file)[0]

    match = re.match(r"(\d{4})(\d{2})(\d{2})\s*-\s*(.+)", base)
    if not match:
        return None, None

    anno, mese, giorno, celebrazione = match.groups()
    data_iso = f"{anno}-{mese}-{giorno}"

    return data_iso, celebrazione.strip()

def estrai_testo_docx(percorso_file):
    """
    Estrae tutto il testo:
    - paragrafi
    - tabelle
    mantenendo l'ordine
    """
    doc = Document(percorso_file)
    parti = []

    # Paragrafi
    for p in doc.paragraphs:
        testo = p.text.strip()
        if testo:
            parti.append(testo)

    # Tabelle
    for table in doc.tables:
        for row in table.rows:
            celle = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if celle:
                parti.append(" | ".join(celle))

    return "\n".join(parti)

def main():
    risultati = []

    for filename in os.listdir(CARTELLA_DOCX):
        if not filename.lower().endswith(ESTENSIONE):
            continue

        percorso = os.path.join(CARTELLA_DOCX, filename)

        print(f"---- filename: {filename}")

        data, celebrazione = estrai_data_e_celebrazione(filename)
        if not data:
            print(f"⚠️  Nome file non conforme, salto: {filename}")
            continue

        print(f"- Data: {data}")
        print(f"- Celebrazione: {celebrazione}")

        testo = estrai_testo_docx(percorso)

        print(f"- testo: {testo}")

        record = {
            "file": filename,
            "data": data,
            "celebrazione": celebrazione,
            "testo_grezzo": testo
        }

        risultati.append(record)

    # 💾 OUTPUT JSON
    output_path = os.path.join(CARTELLA_DOCX, "estrazione_per_llm.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(risultati, f, ensure_ascii=False, indent=2)

    print(f"\n✅ Estratti {len(risultati)} file")
    print(f"📄 Output: {output_path}")

if __name__ == "__main__":
    main()
