# local-audio-transcriptor

Local transcription of audio and video into searchable text, with WhisperX.

- **Repository**: [alesop95/local-audio-transcriptor](https://github.com/alesop95/local-audio-transcriptor)
- **Technologies**: Python, WhisperX (faster-whisper), yt-dlp, ffmpeg, pyannote, SQLite FTS5, argos-translate, Gradio, Ollama
- **Period**: 06/2026 - 10/2026, paused

A command-line tool, with an optional Gradio interface, that turns audio, video and YouTube playlists into timed text, then indexes it so it can be queried. Speech recognition always runs on the computer that executes the command. The network is needed to download from YouTube, to fetch the models the first time and, if wanted, to send the text to a language model hosted elsewhere.

## The path of a recording

```mermaid
flowchart TD
    L["Local file or folder"] --> N["Normalised source"]
    Y["YouTube through yt-dlp"] --> N
    N --> F["ffmpeg: audio in memory at 16 kHz"]
    F --> W["WhisperX: text and alignment"]
    W --> D["Speakers with pyannote, on request"]
    D --> O["txt, srt, vtt, json files"]
    O --> I["SQLite FTS5 index with timestamps"]
    O --> T["Translation with argos-translate"]
    O --> S["Summary and digest"]
    I --> Q["Questions answered with the minute cited"]
    Q --> M["Language model, local or networked"]
    S --> M
```

Decoded audio never touches the disk: ffmpeg sends it down a pipe and the program reads it as an in-memory array. ffmpeg comes with a Python package, so there is nothing to install separately. WhisperX is imported only when needed and sits in its own extra, which lets search, summaries and tests run on a machine without PyTorch. When a language has no alignment model, segment times remain instead of word times. Telling speakers apart requires a Hugging Face token.

## Answers that cite the minute

A question becomes an FTS5 search on its significant terms, the twelve best passages go to the model, and the instructions require it to cite source and timestamp. The search is lexical: anyone asking in words other than the ones spoken may miss the passage, and embeddings are still to be done.

For the language model the code expects an address compatible with the OpenAI API, and the default points to Ollama on the same machine. There is also a direct route to Ollama's native API, added because some versions ignore the context size on the compatible layer and truncate long texts without warning. The summary of a single file has its own ceiling all the same: past 48,000 characters the text is cut. A playlist digest works in two passes and reuses summaries already written.

## The measurements that picked the model

In October 2026 the tool was tried on about 80 hours of recorded lessons, a duration partly estimated from file size. The comparison uses a five-minute sample, on CPU, with the language forced to Italian.

| Model and voice detector | Time for 5 minutes |
|---|---|
| `small`, pyannote | 120 s |
| `medium`, pyannote | 195 s |
| `medium`, Silero | 152 s |

The choice went to `medium` with Silero: it separates sentences better and recovers the opening of the audio, which the other two runs had made up. The price is that it keeps the hesitations of speech. The sample was misleading about total time, though, because loading the model took up half of the test. A whole lesson of 10,002 seconds needed 2,079 seconds with `small`, 4.8 times faster than real time, and the estimate for all the material with `medium` came down to about 21 hours. That figure is still an extrapolation.

Forcing the language carries a risk, noted in the README about an English playlist with an Italian title: imposing the wrong language sends Whisper into meaningless repetition.

## A server that was slow for the wrong reason

Summaries went to a second machine with a graphics card, which was producing 1.91 words per second. A first decision moved them to a local model running at 2.81. The service log then showed the cause: after a reboot Ollama had started before the card's drivers, looked for the GPU only once, and had been working on the processor for five days. Once the service was made to wait, the same model on the same text went to 43.99 words per second and loading dropped from 105.89 to 3.99 seconds. The decision was reversed the same day, and every measurement now records whether it ran on GPU or CPU. When the fix was written up, a cold start of the machine had yet to be tested.

## Long batches that get interrupted

For large folders there is a PowerShell script that picks up where it stopped. At first it treated any video with a text file next to it as done, even a half-written one. It now demands text, subtitles and a last subtitle past 97% of the running time; whatever fails is redone. The same check authorises deleting the video, when asked to.

Trying it on real files exposed a fault that reading the code had not shown. ffprobe writes "300.012000" and Italian Windows reads the dot as a thousands separator: the duration became three hundred million seconds and no video ever counted as complete.

## Status

The application code has not changed since July 2026; October brought the batch script and two checks, one of which stops transcribed speech from entering the repository. The six tests, run by GitHub Actions on Linux and Windows, cover formats, search and statistics. Speech recognition has no automated tests. Semantic search, PDF and EPUB export and a server mode are missing.
