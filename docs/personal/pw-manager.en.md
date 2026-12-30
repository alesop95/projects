# pw-manager

Self-hosted password manager on Vaultwarden, with TLS and dynamic DNS.

- **Repository**: [alesop95/pw-manager](https://github.com/alesop95/pw-manager)
- **Technologies**: Vaultwarden, Caddy, Docker Compose, deSEC (DNS dinamico)
- **Period**: 06/2026, paused

A self-hosted password manager, so that the vault does not depend on a vendor. The server is Vaultwarden, which works with the existing Bitwarden apps, so there was no client to write. The stack was designed and put into service in June 2026 on a virtual machine in Oracle Cloud's free tier. Since then the repository has received almost nothing but updates to its project tooling.

## Three containers, separate jobs

Docker Compose starts three services. Caddy is the only one exposed: it terminates TLS, obtains and renews certificates by itself, and forwards requests to Vaultwarden over the internal network. Vaultwarden keeps the encrypted vault in a SQLite database. The third container is a `curl` loop that tells deSEC's dynamic DNS the machine's address every five minutes.

```mermaid
flowchart TD
  C["Bitwarden clients"] -->|"HTTPS"| P["Caddy"]
  P -->|"internal network"| V["Vaultwarden"]
  V --> D[("SQLite, encrypted vault")]
  U["DNS updater"] --> S["deSEC"]
  E["Ente Auth"] -.->|"TOTP code"| C
  D --> B["Consistent copy"]
  B --> A["age encryption"]
  A -->|"rclone"| O["Object storage"]
```

DNS was meant to go through DuckDNS, which was not responding during setup; with no up-to-date record, the certificate could not be issued either. Switching to deSEC fixed both. The machine is a fallback too, because the free ARM instances were out of capacity. The x86 one used instead has fewer resources, so container logs are capped at three 10 MB files each to keep the disk from filling up.

## The second factor lives outside the vault

Vaultwarden could generate TOTP codes as well. Keeping them there would have put passwords and second factor in one place, so the codes are in Ente Auth, a separate app. The server never sees the master password: the key that opens the vault is derived on the device, and what reaches the server is already encrypted.

## Back up only what cannot be rebuilt

A full image of the machine would not have fitted in the free storage, and was not needed: configuration and containers can be rebuilt from the repository, the database cannot. `vw-backup.sh` takes a consistent copy with SQLite's `.backup` command, without stopping the service, encrypts it with age, uploads it with rclone, and deletes copies older than a configured threshold. The machine holds only the public key, so it can encrypt but not decrypt. It writes to object storage using the identity the cloud assigns to the instance, which leaves no credentials on disk. MEGA was ruled out for the same reason: it would have needed some.

## The project is public, the instance is not

The Compose file and the Caddyfile read their values from environment variables, the scripts from a configuration file, and the repository contains only the template of each. One detail needed correcting: `.gitignore` protects against commits, not against copying the folder to an external drive, so the machine's access key was moved out of the project.

## What has been tested

There are no automated tests. In June three things were checked by hand: restoring the database from a downloaded and decrypted copy, regaining access to the machine, and the containers coming back after a reboot. `status.sh` sums up containers, disk, certificate expiry, DNS and the latest copies on one screen, but it has to be run by hand. The decision log asks for the restore to be repeated periodically, and no further one is recorded after the first.
