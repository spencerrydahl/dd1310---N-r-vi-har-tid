111. När vi har tid

BESKRIVNING AV UPPGIFTEN:
När flera personer ska träffas samtidigt är det inte alltid lätt att hitta den tid som passar alla. Uppgiften går ut på att skriva ett program som låter flera personer välja när de kan träffas genom att komma med förslag på tider och sedan hitta vilka tider som gruppen gemensamt är lediga och kan umgås. Man ska kunna komma med förslag på träffar, ange vilka tider man är tillgänglig, be programmet summera vilken tid som passar bäst, samt avsluta. Vid avlsut ska all ny data sparas på fil mellan körningar.

ALGORITM:
1. Programmet läser in alla förslagna träffar (datum och tid) från filerna förslag.txt och tider.txt. Om filen är tom så börjar programmet med en tom dicitonary.
2. När filerna är inlästa upprepar programmet en loop tills användaren väljer att avsluta. I varje varv presenteras användaaren av menyn och programmet läser in anvädarens val. Beroende på val frågar programmet om relevant infromation: för "förslag på träffar" frågar programmet om tid och namn för träffen och "ange när man kan" frågar programmet om användarens namn samt datum. För samtliga alternativ i menyn anropas den relevanta metoden till valet, med den användarens inlästa infoamtion som parametrar. Om användaren skriver in felaktig information så som ett icke-existerande datum kommer ett felmeddelande skrivas av programmet och gå tillbaka till huvudmenyn. 
3. När användaren slutligen villl avsluta programmet kommer samltig ny data att sparas och skrivas in i de relevanta filerna. 

DATASTRUKTURER:


BESKRIVNING AV KLASS ():



Kort beskrivning av uppgiften
Beskrivning av vad programmet ska göra (algoritm)
Beskrivning av datastrukturen, med bild
Beskrivning av minst en klass, med attribut och metoder
Förslag på funktioner med indata och utdata
Tidsplan: vilka datum och tider du tänker arbeta med uppgiften och vad du planerar att göra varje vecka.
