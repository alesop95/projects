# pw-manager

A complete 24/7 workflow for personal password management, secrets, authenticator with vaultwarden and enteAuth

- **Repository**: [alesop95/pw-manager](https://github.com/alesop95/pw-manager)
- **Tecnologie**: Vaultwarden, Caddy, Docker Compose, deSEC (DNS dinamico)
- **Periodo**: 06/2026 - in corso

Uno stack di password manager self-hosted basato su Vaultwarden, server open source compatibile con le API di Bitwarden, per non dipendere da un fornitore di vault. Caddy fa da reverse proxy con TLS automatico e un piccolo container aggiorna ogni cinque minuti il DNS dinamico di deSEC con l'indirizzo della macchina. Lo stack gira su una VM Oracle Cloud Always Free, con backup del database cifrati con age e copiati su Object Storage con rclone. Come secondo fattore si usa Ente Auth, un'app autenticatore TOTP indipendente dal vault.

Il repository pubblico contiene solo gli artefatti di deployment, cioè il file compose, il Caddyfile, gli script di backup e di stato e il modello delle variabili; hostname, token e valori dell'istanza restano fuori da git.

Lo stack è in uso e il suo sviluppo prosegue. L'intero flusso poggia su servizi gratuiti e non lascia dati identificanti nel repository, e la protezione del vault si regge su una master password ad alta entropia, di cinque o sei parole casuali, e sul secondo fattore TOTP.
