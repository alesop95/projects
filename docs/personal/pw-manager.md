# pw-manager

Password manager self-hosted su Vaultwarden, con TLS e DNS dinamico.

- **Repository**: [alesop95/pw-manager](https://github.com/alesop95/pw-manager)
- **Tecnologie**: Vaultwarden, Caddy, Docker Compose, deSEC (DNS dinamico)
- **Periodo**: 06/2026, fermo

Un gestore di password ospitato in proprio, per non affidare il vault a un fornitore. Il server è Vaultwarden, che parla la stessa lingua delle applicazioni Bitwarden e quindi non richiede di scriverne una. Lo stack è stato progettato e messo in esercizio a giugno 2026 su una macchina virtuale del piano gratuito di Oracle Cloud; da allora il repository ha ricevuto quasi soltanto aggiornamenti degli strumenti di progetto.

## Tre container, compiti separati

Docker Compose avvia tre servizi. Caddy è l'unico esposto: termina il TLS, ottiene e rinnova i certificati da solo e inoltra le richieste a Vaultwarden sulla rete interna. Vaultwarden tiene il vault cifrato in un database SQLite. Il terzo container è un ciclo di `curl` che ogni cinque minuti comunica al DNS dinamico di deSEC l'indirizzo della macchina.

```mermaid
flowchart TD
  C["Client Bitwarden"] -->|"HTTPS"| P["Caddy"]
  P -->|"rete interna"| V["Vaultwarden"]
  V --> D[("SQLite, vault cifrato")]
  U["Aggiornamento DNS"] --> S["deSEC"]
  E["Ente Auth"] -.->|"codice TOTP"| C
  D --> B["Copia coerente"]
  B --> A["Cifratura con age"]
  A -->|"rclone"| O["Object storage"]
```

Il DNS doveva passare da DuckDNS, che durante l'installazione non rispondeva: senza un record aggiornato anche il rilascio del certificato falliva. Il cambio a deSEC ha risolto entrambe le cose. Pure la macchina è un ripiego, perché le istanze ARM gratuite erano esaurite. Quella x86 ottenuta al loro posto ha meno risorse, e i log dei container sono limitati a tre file da 10 MB ciascuno per non riempirle il disco.

## Il secondo fattore sta fuori dal vault

Vaultwarden saprebbe generare anche i codici TOTP. Tenerli lì avrebbe messo password e secondo fattore nello stesso posto, quindi i codici stanno in Ente Auth, un'applicazione indipendente. Il server non vede mai la password principale: la chiave che apre il vault si deriva sul dispositivo e sul server arrivano dati già cifrati.

## Si salva solo ciò che non si può rifare

Un'immagine completa della macchina non sarebbe entrata nello spazio gratuito, e non serviva: configurazione e container si ricostruiscono dal repository, il database no. `vw-backup.sh` ne fa una copia coerente con il comando `.backup` di SQLite, senza fermare il servizio, la cifra con age e la carica con rclone, poi elimina le copie più vecchie della soglia impostata. La macchina possiede la sola chiave pubblica, con cui può cifrare e non decifrare. Per scrivere sull'object storage usa l'identità che il cloud assegna all'istanza, così su disco non restano credenziali; per lo stesso motivo è stato escluso MEGA, che ne avrebbe richieste.

## Pubblico il progetto, non l'istanza

Il file Compose e il Caddyfile leggono i valori da variabili d'ambiente, gli script da un file di configurazione, e di entrambi il repository contiene soltanto il modello. Un dettaglio ha richiesto una correzione: `.gitignore` protegge dai commit e non dalle copie della cartella su un disco esterno, quindi la chiave di accesso alla macchina è stata spostata fuori dal progetto.

## Che cosa è stato provato

Non ci sono test automatici. A giugno sono stati verificati il ripristino del database da una copia scaricata e decifrata, il recupero dell'accesso alla macchina e la ripartenza dei container dopo un riavvio. `status.sh` riassume in una schermata container, disco, scadenza del certificato, DNS e ultime copie, ma va lanciato a mano. Il registro delle decisioni chiede di ripetere periodicamente il ripristino, e dopo la prima volta non ne risultano altri.
