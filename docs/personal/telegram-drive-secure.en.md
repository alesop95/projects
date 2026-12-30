# telegram-drive-secure

Customisation of Telegram-Drive, a desktop app that stores files on Telegram.

- **Repository**: [alesop95/telegram-drive-secure](https://github.com/alesop95/telegram-drive-secure)
- **Technologies**: Tauri, Rust, React (third-party code)
- **Period**: 07/2026, paused

A personal copy of [Telegram-Drive](https://github.com/caamer20/Telegram-Drive), an open source desktop application by another author that uses a Telegram account as file storage. The idea was to encrypt files on the computer before sending them, so that Telegram would only ever hold unreadable blocks. All of the application code is the original author's. What belongs to this project is the import, the threat model, the encryption design and a first reading of the configuration. The encryption has not been written: today the program behaves like the original.

## Where encryption would have to go

At the imported version, 1.9.7, the original has a React interface and a Rust core held together by Tauri, roughly 12,400 lines of Rust and 16,700 of TypeScript. The user's folders are private channels, and transport goes through Grammers, a Rust client for Telegram's protocol.

```mermaid
flowchart TD
    F["Local file"] --> G["Upload through Grammers"]
    U["File from a web address"] --> G
    A["Local REST API"] --> G
    X["Block encryption (planned)"] -.-> G
    G --> T["Telegram: channels as folders"]
    T --> L["Block reads"]
    Y["Decryption (planned)"] -.-> L
    L --> S["Local streaming"]
    L --> D["Downloads, previews, archives"]
```

The design document puts encryption in "the pre-upload path", singular. The code has three: the file the user picks, the one fetched from a web address and the one received by the REST API, each with its own call to Grammers. There are nine block reads, scattered across downloads, streaming, transcoding, archives and video metadata. So a single choke point has to come before the crypto module, because one forgotten branch is enough to send a file in the clear.

Streaming is the delicate case. The local server aligns requests to 512 KB, since Telegram may otherwise return shifted data, and then trims the excess bytes. Every encrypted block carries an authentication tag, which means positions in the encrypted file no longer match those in the original, and that arithmetic has to be redone.

## The key design

A master key is derived from the passphrase with Argon2id, which makes brute-force attempts expensive. Each file then has its own random key, wrapped by the master key, and its content is encrypted in blocks with an authenticated cipher from the XChaCha-Poly1305 family; AES-256-GCM is still open as an alternative. Names and folder structure go into an encrypted index, because a file name already gives a lot away. Lose both the passphrase and the recovery key and the data is gone.

The document also states what stays uncovered: a computer compromised while the vault is open exposes the keys in memory.

On rereading, one point does not add up. The promised benefit is changing the passphrase by rewrapping only the file keys. Yet the format puts the wrapped key in the header of every uploaded file, so a change would force all of them to be uploaded again. Either the wrapped keys live in the index, or the master key has to be random and itself protected by the passphrase.

## Why I stopped there

In July 2026 the development machine had no Rust compiler. The first phase calls for test vectors and a full encrypt-decrypt round trip, and the imported code contains no tests. Writing cryptography without being able to compile it would have produced files that look finished and are worth nothing, so the recorded decision was to postpone it and work on what could be checked by reading.

Three lines of the application have changed since the import: identifier, product name and window title. Automatic updates still point to the original author's releases, signed with their key, so a build made from here would update itself back into the original. The advertising panels have to go too. The project notes looked for AdMob and found none; the desktop interface loads ads from a different network.

## Import and licence

The code came in as a clean import rather than a GitHub fork, to keep it in the repository that already held the design document. The price was losing the original's history; `NOTICE.md` records the author, the starting commit and what was left out.

The imported version declared the MIT licence in its README without including a licence file. In December 2026 the original added that file, and the choice is GPL-3.0. Meanwhile it has reached version 4.7. Picking the work up again would mean starting from there, under the new terms, and not from July's code. The project is on hold.
