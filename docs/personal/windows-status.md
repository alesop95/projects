# windows-status

Impianto riproducibile che porta un Windows 11 appena installato a uno stato alleggerito, protetto e documentato.

- **Repository**: [alesop95/windows-status](https://github.com/alesop95/windows-status)
- **Tecnologie**: PowerShell 5.1, Python, winget, Veeam Agent
- **Periodo**: 06/2026 - in corso

Uno strumento a riga di comando per tre momenti della vita di un PC Windows 11: prepararlo da zero, sapere in che stato è, capire che cosa si è guastato. È scritto in Windows PowerShell 5.1, con qualche parte in Python, e si usa da un menu di 41 voci (`Avvia.ps1`), 12 delle quali modificano il sistema e lo dichiarano prima. Il repository è pubblico e contiene solo gli script: le fotografie delle macchine, le scelte del profilo e le eccezioni restano in file che git ignora.

## La macchina si descrive da sola

La prima decisione del registro dice che lo stato del PC non si scrive a mano. `Snapshot-Stato.ps1` legge hardware, account, software, servizi, rete e postura di sicurezza e scrive CSV e testo; `Compare-Snapshot.ps1` mette a confronto due fotografie e in coda elenca gli allarmi, divisi in 19 categorie, dal nuovo amministratore locale al driver non firmato. Il formato testuale serve proprio al confronto, che su un file binario sarebbe illeggibile.

```mermaid
flowchart TD
  M["Avvia.ps1"] --> S["Snapshot-Stato"]
  S --> R["Oscuramento dei segreti"]
  R --> F["Fotografia in CSV e testo"]
  F --> C["Compare-Snapshot"]
  C --> A["Allarmi per categoria"]
  M --> B["Allinea-BestPractice"]
  B --> F2["Divario dal baseline"]
  M --> P["Prima-Installazione"]
  J["strumenti.json: commit e SHA-256"] --> D["Controllo del digest"]
  P --> D
  D --> T["Strumenti di terze parti"]
  T --> S
  P -.-> H["previsto: Prometheus, Loki e Grafana"]
```

I segreti vengono coperti prima di arrivare sul disco. Per BitLocker la fotografia registra l'identificativo del protettore e mai la chiave: se fra due date l'identificativo cambia, la chiave è stata rigenerata e la copia custodita altrove va aggiornata.

La stessa logica ha corretto un punto cieco. In un caso reale una partizione di ripristino era stata cancellata e ricreata nello stesso posto, e il backup a livello di volume aveva smesso di riconoscerla. Numero, lettera e dimensione delle partizioni erano identici a prima, quindi il confronto taceva. Ora la fotografia conserva il GUID di volume, che è il dato memorizzato dal programma di backup.

## Codice di altri, con la catena di custodia

Per togliere le funzioni di IA e le app preinstallate esistono già RemoveWindowsAI e Win11Debloat, e riscriverli non aveva senso. Il problema era il modo in cui si lanciano: una riga che scarica ed esegue ciò che si trova a un indirizzo in quel momento. `Prima-Installazione.ps1` li prende a un commit fissato, confronta lo SHA-256 del file di ingresso con il manifesto e si ferma se non torna. Prima di modificare qualcosa crea un punto di ripristino e chiede conferma che esista un'immagine del sistema, perché i pacchetti tolti da RemoveWindowsAI non li recupera nessuno. Non riavvia mai da sé, e su un PC unito a un dominio, a un tenant o a un MDM si rifiuta di partire senza un'opzione esplicita.

Il blocco è scattato alla prima corsa vera, il 24 dicembre 2026, su un file autentico: Git per Windows aveva convertito i fine riga in CRLF durante il clone. La correzione è stata clonare con `core.autocrlf=false`, lasciando il controllo severo com'era, e una prova riproduce il caso.

Il baseline di sicurezza ha 15 controlli. Dieci si possono applicare, uno alla volta e con l'istruzione per tornare indietro; cinque vengono solo segnalati. Secure Boot e BitLocker, per esempio, uno script non li può attivare senza rischi.

## Sette gigabyte al giorno

L'indagine più lunga riguarda una memoria vincolata che cresceva di circa 7 GB al giorno senza che nessun processo la dichiarasse. Un campionatore ha raccolto 771 misure su tre avvii. La correlazione da sola non bastava, perché tutto ciò che cresce nel tempo correla e anche il servizio di backup superava 0,9. Ha deciso la pendenza: un solo processo, un componente del software ASUS per la scheda madre, costava fra 259 e 274 KB per handle in tutti e tre gli avvii. Lo strumento ha poi contato le sezioni di memoria che quel processo teneva aperte e, terminato il processo, sono tornati liberi 5,7 GB, il 98% del valore misurato.

`Diagnostica-Vincolata.ps1` ripete lo stesso percorso su altri casi. Altri documenti raccontano una chiavetta guasta che ha bloccato le interrogazioni ai dischi per tre giorni e il recupero di sessioni di lavoro da una copia shadow.

## Che cosa non è ancora provato

Sul portatile personale sono girati il debloat e lo spegnimento di nove fra servizi, attività e avvii automatici. Quest'ultimo non ha liberato RAM in modo visibile: a parità approssimativa di programmi aperti, i megabyte disponibili erano 734 prima e 715 dopo. Un'installazione completa partendo da un Windows vergine non è stata ancora fatta, e l'ora e mezza indicata nella guida è una stima.

Il monitoraggio continuo è scritto ma spento. Gli script generano le configurazioni di Prometheus, Loki e Grafana e installano gli agenti; la macchina che dovrebbe ospitarli non è stata scelta. Netdata era il candidato iniziale ed è stato scartato su Windows perché nel piano gratuito blocca il cruscotto locale.

Le prove automatiche sono 71 in quattro file Python e girano prima di ogni commit. Coprono la prima installazione, la preparazione della postazione e l'anonimizzazione; gli altri script PowerShell si verificano a mano, compreso l'oscuramento dei segreti, per cui una suite Pester è stata ipotizzata e mai decisa.
