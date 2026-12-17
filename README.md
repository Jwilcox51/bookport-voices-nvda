# BookPort Voices (Prototype) for NVDA

By Johnathon Wilcox.

A first prototype NVDA add-on bundling the Samantha (`sam0.mp3`) and Tom
(`tom0.mp3`) BookPort Plus voice samples.

## Commands

- **NVDA+Alt+S** — play the Samantha sample
- **NVDA+Alt+T** — play the Tom sample
- **NVDA+Alt+X** — stop the sample

## Status

This is a sample player, not a text-to-speech synthesizer yet. The MP3 files
are recordings, not a speech engine or voice data, so they cannot speak
arbitrary NVDA text. A real synthesizer needs a lawful engine providing the
Samantha and Tom voices (the BookPort Plus uses Nuance Vocalizer voices),
followed by an NVDA synth driver, Windows/NVDA testing, and then an iOS
companion app as far as Apple's platform allows.

Related discussion: https://github.com/ZirekHQ/dengjen-nvda/issues/421

## Building

Run `python build.py`. The package is written to
`dist/bookportVoicesPrototype-0.1.1.nvda-addon`.

## Licence

The add-on code in this repository is licensed under the GNU General Public
License version 2. The bundled Samantha/Tom MP3 recordings are **not**
covered by that licence; rights in those recordings remain with their
respective owners, and redistribution permission should be confirmed before
any public store listing.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of this version.

## Python compatibility

Compatible with current Python version used by NVDA 2026 and later: Python 3.13, 64-bit. Pure Python, no native DLLs; compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA, subject to API/testing.

