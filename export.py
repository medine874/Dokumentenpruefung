import csv

with open("xml.xml", encoding="utf-8") as f:
    text = f.read()

bloecke = text.split("<Eintrag>")
bloecke.pop(0)

gueltig = []
fehler = []

for block in bloecke:
    block = block.split("</Eintrag>")[0]

    doc_id = ""
    if "<ID>" in block and "</ID>" in block:
        doc_id = block.split("<ID>")[1].split("</ID>")[0]

    titel = ""
    if "<Titel>" in block and "</Titel>" in block:
        titel = block.split("<Titel>")[1].split("</Titel>")[0]

    version = ""
    if "<Version>" in block and "</Version>" in block:
        version = block.split("<Version>")[1].split("</Version>")[0]

    if version.startswith("v") and titel != "":
        gueltig.append([doc_id, titel, version])
    else:
        fehler.append([doc_id, titel, version])

with open("export.xml", "w", encoding="utf-8") as f:
    f.write("<Datensaetze>\n")
    for eintrag in gueltig:
        f.write("  <Eintrag>\n")
        f.write("    <ID>" + eintrag[0] + "</ID>\n")
        f.write("    <Titel>" + eintrag[1] + "</Titel>\n")
        f.write("    <Version>" + eintrag[2] + "</Version>\n")
        f.write("  </Eintrag>\n")
    f.write("</Datensaetze>\n")

with open("errors.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["ID", "Titel", "Version"])
    for eintrag in fehler:
        writer.writerow(eintrag)

print("Fertig!")