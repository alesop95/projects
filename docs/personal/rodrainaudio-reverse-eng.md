# rodrainaudio-reverse-eng

Report di reverse engineering hardware di un amplificatore per cuffie con DAC USB.

- **Repository**: [alesop95/rodrainaudio-reverse-eng](https://github.com/alesop95/rodrainaudio-reverse-eng)
- **Tecnologie**: LaTeX, analisi hardware di un DAC ES9023
- **Periodo**: 12/2025 - 06/2026, fermo

Un report tecnico in LaTeX di reverse engineering hardware su un economico amplificatore per cuffie a marchio "Rod Rain audio", un rebrand con un modulo DAC USB integrato. Lo chassis sembra ispirato all'amplificatore per cuffie Beyerdynamic A1, da verificare, mentre il percorso del DAC combina un ricevitore USB-I2S della classe SA9023 (sigla da confermare) con un chip DAC ESS ES9023, ricostruito da datasheet, ispezione visiva della scheda e comportamento osservato sotto Windows 11.

Il documento separa ciò che è osservato o documentato da ciò che resta ipotesi, e una sezione corregge quattro assunzioni errate di una bozza precedente, fra cui l'aver trattato l'ES9023 come un dispositivo USB invece che come un DAC a ingresso I2S alimentato da un ricevitore USB separato, e una stima sbagliata di impedenza di uscita e guadagno dell'amplificatore (il valore corretto, circa 100 ohm, è un'ipotesi ricavata da misure di terzi sull'A1, non ancora misurata sul dispositivo). Si chiude con procedure di misura per le domande ancora aperte e un modello SPICE parametrico.
