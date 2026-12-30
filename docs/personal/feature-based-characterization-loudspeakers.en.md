# feature-based_characterization_loudspeakers

Master's thesis: predicting how a loudspeaker is perceived from objective measurements alone.

- **Repository**: [alesop95/feature-based_characterization_loudspeakers](https://github.com/alesop95/feature-based_characterization_loudspeakers)
- **Technologies**: MATLAB (GUIDE, Statistics and Machine Learning Toolbox), Reaper with OSC, Python (SciPy)
- **Period**: 01/2020 - 05/2020, completed

Master's thesis in Telecommunication Engineering at Politecnico di Milano, Sound Engineering and Musical Acoustics track, academic year 2019-2020. The question: can you estimate how a loudspeaker sounds from its measurements, without a listening test? With the data I collected, the answer is no. What the work offers is the method and an explanation of that no. The thesis and the code are both in the repository.

## The listening test

Fifteen people, thirteen with listening experience and two high-school students, rated four woofers and, in a separate session, four tweeters. The drivers played one at a time, in identical sealed boxes hidden behind acoustically transparent curtains, in a treated room with a reverberation time between 0.15 and 0.2 seconds. Three tracks and three questions: loudness, timbral balance, preference. That makes 36 ratings per session, in about half an hour.

The interface is written in MATLAB and does three jobs: it decides what plays, asks for the rating and saves it. It sends audio to the sound card and, through OSC on a local UDP port, mutes every Reaper track except the one feeding the right driver. Reaper sits in the middle because each track carries its own equalisation: all the woofers share the same cut-off at 4 kHz, otherwise people would have been rating bandwidth rather than the driver. Levels are matched at 75 dB(A) with pink noise, and the tracks are matched to each other in LUFS.

```mermaid
flowchart TD
  G["MATLAB interface"] -->|"audio"| S["Sound card, loopback"]
  G -->|"OSC, mute"| R["Reaper: 4 equalised tracks"]
  S --> R
  R --> A["4 hidden drivers"]
  A --> P["15 listeners"]
  P -->|"ratings"| Y["Ratings per attribute"]
  A -->|"sweep in REW"| M["On-axis response and distortion"]
  M --> X["13 descriptors plus driver parameters"]
  Y --> L["Listener-weighted mean"]
  X --> F["Regressions and PLS"]
  L --> F
```

The slider shows no numbers, because listeners tend to settle on the tick marks. Ratings are absolute, one sound and one question at a time. Comparing several drivers side by side would have been easier on the listeners, but every score would then have depended on its neighbours.

The presentation order is a compromise. A balanced Latin square needs as many people as trials, and I had 36 trials and 15 listeners. I used a cyclic 36x36 square and drew fifteen rows from it: everyone starts at a different point, but within the sequence each trial always follows the same one, so the influence of one listen on the next is not balanced out.

## From curves to numbers

Each driver was measured in the room with a logarithmic sweep. The on-axis response and the harmonic distortion yield thirteen descriptors: centroid, rolloff, kurtosis, entropy, flatness and others borrowed from music analysis, applied here to a response curve instead of a song. Some are per-band vectors, and with the electromechanical parameters the total reaches 59 columns for woofers and 31 for tweeters.

The fifteen sets of ratings are merged into one per attribute, giving less weight to anyone who strays from the group mean. The repository also holds a STATIS variant, written but not used in the final model.

## Why it does not predict

Fifty-nine columns and four drivers. Repeating the rows for the three tracks brings the observations to twelve, but only four are distinct. The code shows how the 70/30 split between training and test works:

```matlab
Y_3WAY_WOOF_TRAIN = Y_3WAY_WOOF(:,attr,train_indexes);
Y_3WAY_WOOF_TEST = Y_3WAY_WOOF(:,attr,test_indexes);
switch attr
    case 1
        X_train = X1;
        X_test = X1;
```

It is the listeners that get split; the drivers are the same on both sides. The model is therefore never tested on a driver it has not seen, and it fails even so. Linear, stepwise and polynomial SVR regression, with five descriptors picked by ReliefF, give a negative R² on the test set: worse than always answering with the mean. PLS on loudness reaches 0.63 in training and goes negative again in test.

To see what more drivers would have changed, I kept the real ratings and swapped the measurements for twelve rows of random numbers. The metrics improve a good deal and the coefficients stay non-significant. With so few points, even a good R² would have proved nothing.

The ratings had little to give either. One-way ANOVA confirms that listeners differ from one another, but the correlation of individuals with the group mean averages only 0.08 to 0.28 depending on the question, and the mean preferences of the four woofers between 0.46 and 0.49 on a scale from zero to one. Almost all of them said that rating a single driver in absolute terms felt unnatural.

## Against a published model

With no further listening sessions possible, I widened the measurements instead: 35 woofers, their full response rebuilt by joining the measured far field with low frequencies computed from the linear parameters. On those curves I applied a preference model already validated in the literature, though built for complete loudspeakers, lowering the upper limit of its bands to about 3.5 kHz. The model ranks the highest-grade woofer first; my listeners had ranked it last. Once the curtains came down, nearly half of them said that one should have been the favourite without a doubt.

The thesis estimates what it would take: about 860 ratings per attribute, meaning 14 drivers with four tracks and the same panel.

## What can be rerun

Raw measurements and ratings are not in the repository, so the code can be read but the results cannot be regenerated. The full regression is there for the woofers; the tweeter script stops after loading the data.
