# PDF vorlesen lassen und die richtige Uhrzeit finden

Trifft sich Gruppe B um neun Uhr? Stell dir vor, du möchtest dich für eine Fahrradwerkstatt anmelden und hast den Aushang als PDF bekommen. Auf dem Blatt stehen zwei Gruppen mit ihren Anfangszeiten nebeneinander. Wenn du den Text Zeile für Zeile liest, kann die erste Uhrzeit plötzlich zur falschen Gruppe gehören.

Ich bin der Autor von VoiceHue. Beim Schreiben dieses Beitrags hat mir eine KI geholfen.

## Probiere es mit beiden Fassungen aus

Lade dir die beiden Dateien [Zweispaltiger Aushang](https://raw.githubusercontent.com/voicehue/voicehue/main/examples/field-notes/werkstatt.pdf) und [Einspaltige Lesefassung](https://raw.githubusercontent.com/voicehue/voicehue/main/examples/field-notes/lesefassung.pdf) herunter. Öffne anschließend [PDF vorlesen lassen](https://voicehue.com/de/pdf-vorlesen?utm_source=github&utm_medium=referral&utm_campaign=werkstatt_de) und klicke auf „Datei auswählen“. Wähle zuerst den zweispaltigen Aushang.

Lies in der Textvorschau bis zur ersten Uhrzeit. Welche Gruppe steht unmittelbar davor?

## Was in der Textvorschau stand

Bei unserem Test auf der deutschen VoiceHue-Seite haben wir nur die Textvorschau im Reader geprüft. Wir haben keine Sprachausgabe erzeugt.

Beim zweispaltigen Aushang sahen wir folgende Reihenfolge.

„1. Gruppe A 3. Gruppe B 2. Beginn um neun Uhr. 4. Beginn um elf Uhr.“

Klicke jetzt auf „Andere Datei öffnen“ und wähle die einspaltige Lesefassung. Hier stand bei unserem Test die folgende Reihenfolge.

„1. Gruppe A 2. Beginn um neun Uhr. 3. Gruppe B 4. Beginn um elf Uhr.“

Gruppe B trifft sich also um elf Uhr. Um neun Uhr beginnt Gruppe A.

## Warum die Zeichenzahl allein wenig verrät

Bei beiden Dateien zeigte die Vorschau „199 Zeichen“ an. Die Wörter können vollständig sein und trotzdem in einer Reihenfolge erscheinen, die eine Uhrzeit der falschen Gruppe zuordnet.

Wenn du selbst einen Aushang gestaltest, kannst du Gruppe und Uhrzeit jeweils in eine eigene Zeile schreiben.

Gruppe A beginnt um neun Uhr.

Gruppe B beginnt um elf Uhr.

So steht bei jeder Uhrzeit ausdrücklich, für wen sie gilt.

Wenn du anschließend eine Cloud-Stimme verwendest, wird der vorzulesende Text an den Anbieter der Stimme übertragen.
