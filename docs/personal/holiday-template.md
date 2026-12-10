# holiday-template

Template di web app per pianificare un viaggio in due, sincronizzato con Firebase.

- **Repository**: [alesop95/holiday-template](https://github.com/alesop95/holiday-template)
- **Tecnologie**: JavaScript (moduli ES), Firebase Firestore e Hosting, Leaflet, Python, FastAPI
- **Periodo**: 06/2026 - in corso

Template per costruire progressive web app di pianificazione di viaggi condivisa fra due persone. Una shell HTML e JavaScript unica, divisa in moduli ES, gestisce rendering, stato e sincronizzazione con Firebase e non si modifica mai; ogni viaggio ha una propria cartella sotto `trips/` con un solo file di configurazione per itinerario, ristoranti, marker sulla mappa e checklist. Tutti i viaggi condividono un progetto Firebase e sono separati in Firestore da un identificativo, così la checklist si sincronizza in tempo reale fra i due dispositivi senza un backend per viaggio. Ogni scheda si stampa in PDF.

Accanto al planner ci sono quattro servizi FastAPI, per ora solo locali: ricerca voli (scraping di Google Flights), ricerca alloggi, punti di interesse da OpenStreetMap e un servizio che li combina in un'unica risposta, chiamato dalla shell in una scheda di pianificazione. Due fonti di dati sui voli, Amadeus e Kiwi Tequila, sono state integrate e poi rimosse quando hanno chiuso l'accesso self-service. Il lavoro è in corso: la pubblicazione dei servizi non è ancora fatta.
