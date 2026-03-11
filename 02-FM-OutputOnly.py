import numpy as np
import time
import sounddevice as sd

duration = 2.5  # playback duration in seconds
Fs = 48000      # Sample rate (Hz)

# Simple Digitally Controlled Oscillator. Processes sound in arbitrary length blocks.
# t0 is used to store the start time of the next block to ensure phase continuity.
class DCO:
    def __init__(self):
        self.t0 = 0
    def process(self, frequency, modulator, nSamples):
        t = self.t0 + np.arange(nSamples).reshape(nSamples,1) / Fs    # Array of time values in seconds since DCO started
        self.t0 += nSamples / Fs                                      # Store the start time of next block
        return np.sin(2*np.pi*frequency*t + modulator)                # Phase modulated sine wave

# Two-operator synth needs two DCOs
dco1 = DCO()
dco2 = DCO()

# Main audio processing function. Called every time a block needs processing.
def callback(outdata, nFrames, time, status):
    if status:
        print(status)

    # dco1 is a pure sine wave generator, used to modulate dco2
    mod = 1.5 * dco1.process(440.0, 0, nFrames)      # Adjust the multiplier to increase/decrease modulation index
    snd = 0.5 * dco2.process(440.0, mod, nFrames)    # Adjust the multiplier to change output volume

    outdata[:] = snd

# OutputStream only generates audio, no audio input
with sd.OutputStream(samplerate=Fs, channels=2, callback=callback):
    time.sleep(duration)                            # Nothing to do but wait. Callback function is automatically called
