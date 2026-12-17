# BookPort Voices (Prototype)

Version 0.1.1, by Johnathon Wilcox.

This prototype NVDA add-on bundles the two BookPort Plus voice samples
Johnathon supplied:

- `sam0.mp3` — Samantha
- `tom0.mp3` — Tom

## Commands

- **NVDA+Alt+S** — play the Samantha sample
- **NVDA+Alt+T** — play the Tom sample
- **NVDA+Alt+X** — stop the sample

## Important: this is not a synthesizer yet

The MP3 files are recordings of the voices. They are not a text-to-speech
engine and not voice data, so this prototype cannot speak arbitrary text
from NVDA yet. Playing the samples is a first step that proves the packaging,
commands, and audio path.

## Roadmap to a real BookPort synthesizer

1. Use a lawful speech engine that provides the Samantha and Tom voices
   (the BookPort Plus uses Nuance Vocalizer voices), for example a licensed
   Vocalizer voice package for NVDA or SAPI 5, respecting its licence.
2. Add an NVDA synthesizer driver (`synthDrivers`) that sends NVDA speech
   sequences to that engine, with voice, rate, pitch, and volume settings.
3. Test with NVDA on Windows, including cancellation, index reporting,
   punctuation, and spelling.
4. After the NVDA add-on works, build the iOS companion app as a
   compatibility layer as far as Apple allows: VoiceOver itself does not
   accept arbitrary third-party synthesizer voices system-wide, so the iOS
   side will likely be a standalone reader/player app using licensed voices
   or Apple speech, rather than a replacement VoiceOver voice.

## Sample sources

- Samantha: https://aphassets.blob.core.windows.net/aphtech/bt_image/sam0.mp3
- Tom: https://aphassets.blob.core.windows.net/aphtech/bt_image/tom0.mp3

Related discussion: https://github.com/ZirekHQ/dengjen-nvda/issues/421

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of this version.
