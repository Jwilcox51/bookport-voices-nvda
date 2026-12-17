"""BookPort Voices prototype for NVDA.

This first prototype bundles the Samantha (sam0.mp3) and Tom (tom0.mp3)
BookPort Plus voice samples Johnathon supplied and lets NVDA users play or
stop them from the keyboard.

It is deliberately not a synthesizer driver yet: MP3 samples are recordings,
not a text-to-speech engine or voice data, so they cannot speak arbitrary
NVDA text. The next step toward a real synthesizer is a licensed Vocalizer
Samantha/Tom voice (the BookPort Plus voices) or another lawful TTS engine
that an NVDA synth driver can call.
"""

import ctypes
import os

import globalPluginHandler
import ui
from scriptHandler import script


ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLES = {
    "samantha": ("Samantha", os.path.join(ADDON_DIR, "samples", "sam0.mp3")),
    "tom": ("Tom", os.path.join(ADDON_DIR, "samples", "tom0.mp3")),
}
ALIAS = "bookportVoicesSample"


def _mci(command):
    """Send a Windows MCI command; return True on success."""
    try:
        result = ctypes.windll.winmm.mciSendStringW(command, None, 0, None)
    except Exception:
        return False
    return result == 0


def _stop_sample():
    _mci(f"stop {ALIAS}")
    _mci(f"close {ALIAS}")


def _play_sample(key):
    name, path = SAMPLES[key]
    if not os.path.isfile(path):
        ui.message(f"BookPort Voices: the {name} sample file is missing.")
        return
    _stop_sample()
    # Quote the path for MCI; the alias keeps later stop/close commands simple.
    if not _mci(f'open "{path}" type mpegvideo alias {ALIAS}'):
        ui.message(f"BookPort Voices: could not open the {name} sample.")
        return
    if not _mci(f"play {ALIAS}"):
        _stop_sample()
        ui.message(f"BookPort Voices: could not play the {name} sample.")
        return
    ui.message(f"Playing the BookPort {name} sample. Press NVDA+Alt+X to stop.")


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(
        description="Play the BookPort Samantha voice sample",
        gesture="kb:NVDA+alt+s",
    )
    def script_playSamantha(self, gesture):
        _play_sample("samantha")

    @script(
        description="Play the BookPort Tom voice sample",
        gesture="kb:NVDA+alt+t",
    )
    def script_playTom(self, gesture):
        _play_sample("tom")

    @script(
        description="Stop the BookPort voice sample",
        gesture="kb:NVDA+alt+x",
    )
    def script_stopSample(self, gesture):
        _stop_sample()
        ui.message("BookPort voice sample stopped.")

    def terminate(self):
        _stop_sample()
