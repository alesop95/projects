# retrogame-mod-pok-dev

Research and code for moving game data across consoles and generations.

- **Repository**: [alesop95/retrogame-mod-pok-dev](https://github.com/alesop95/retrogame-mod-pok-dev)
- **Technologies**: Python, C# with PKHeX.Core, save formats of generations 1-3
- **Period**: 08/2026 - ongoing

Code and procedures for reading, repairing and moving Pokémon save data, from an Emerald cartridge all the way to Pokémon HOME. The repository is public and holds eleven sub-projects. The active one runs against a deadline I don't control: Pokémon Bank, the only route from the 3DS games to HOME, shuts down on 26 February 2027.

## A format that punishes mistakes

A third-generation save is 128 KiB of flash holding two alternating copies, each made of fourteen 4096-byte sections. Every Pokémon inside takes 80 bytes, 48 of them encrypted and split into four blocks that can sit in any of 24 orders. The personality value picks the order and, together with the trainer ID, acts as the key. If the checksum is wrong, the game turns the Pokémon into a Bad Egg.

The `pokebridge` library reads and writes these formats from the first to the third generation using nothing but the Python standard library. Offsets come from the pret disassemblies, because encyclopedias get it wrong exactly where it hurts: one describes the Pokémon checksum as a sum of bytes, while the game adds 16-bit words.

Writing a record into storage also means knowing that the logical data is spread across sections. The library splits the block, recomputes the checksums of the sections it touched and returns bytes. Saving the file is left to the caller.

## Two routes, both ending in a read-back

```mermaid
flowchart TD
  C["GBA cartridge"] --> L["Two reads, same SHA-256"]
  L --> P["Python repair script"]
  P --> D["Byte-by-byte diff"]
  D --> W["Write and read back"]
  R["Requests in JSON"] --> G["C# generator on PKHeX.Core"]
  G --> V["Legality verdict"]
  V --> F["Written files read again"]
  F --> S["Copy of a 3DS save"]
  S --> B["Pokémon Bank"]
  B --> H["Pokémon HOME"]
```

The first route is for real cartridges. A GBxCart RW reader dumps the save twice, onto two drives, and work continues only if the hashes match. After writing, the cartridge is read again and the whole file compared.

The second produces the specimens the collection lacks: distributions that closed years ago, in-game trades, encounters that will have no way into HOME once Bank is gone. They are generated, not caught. At first there was one Python generator per encounter type, and every PKHeX verdict turned up a rule it had missed. Since September 2026 Python decides what is needed and the PKHeX library builds and judges it. The first batch made that way had 355 legal specimens out of 355. The cost is reproducibility: the library uses a random generator that can't be seeded, so the files are kept along with their hashes.

## The green tests that proved nothing

The sixth-generation storage reader applied the block permutation backwards. The tests passed. Reading and writing shared the same mistake, so one undid the other, and the checksum doesn't depend on block order. The bug surfaced by counting: the reader found about 10% fewer specimens than PKHeX listed, in all three files tried. Every reader since then has at least one check whose expected value comes from somewhere else.

The judge needs the same treatment. For the GameCube games the library approved the object in memory, but my program wrote its bytes in a different format from the expected one: 143 files that PKHeX called valid and `pokebridge` couldn't make sense of. The verdict is about the object, so the file always gets read again.

## Emerald's bag

An Action Replay code had filled the key items pocket with Poké Balls from the thirteenth slot onwards. Fixing it with more codes would have meant guessing memory addresses on a 788-hour save. I bought the reader and repaired the file instead. In Emerald the bag quantities are XORed with a 32-bit key while the PC storage ones are not, so an absurd number in the bag is normal and in the PC it is damage.

The repair was written and checked in the game in September. In November I noticed the Coin Case was missing: the pocket had been rebuilt without comparing it to the flags for items received, which live in the same save. The corrected file is ready and has not been written yet.

## Where it stands

On 22 December 2026 HOME held 8644 specimens out of 9000 slots. Three batches are ready and waiting for space; two more won't fit and that decision is open. The step from Bank to HOME can't be observed, only the total can, and twice it rose by less than expected because some forms can't be transferred.

`pokebridge` has 206 tests, run again on 29 December 2026. Around it are 144 Python programs and 40 C# projects in the tools folder, and 169 recorded decisions. Of the original-hardware bridge between Game Boy and Game Boy Advance, the library and the Link Cable study exist; the transport doesn't, and none of the four possible routes has been picked. Wireless trading with a Nintendo Switch stopped at research. Replacing the battery in Game Boy cartridges is documented but not done, and two of them had already lost their save.
