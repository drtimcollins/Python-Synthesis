import numpy as np
import time
import sounddevice as sd

duration = 2.5  # playback duration in seconds
Fs = 48000      # Sample rate (Hz)

# Simple Sine Wave Oscillator. Processes sound in arbitrary length blocks.
# t0 is used to store the start time of the next block to ensure phase continuity.
class SineWave:
    def __init__(self):
        self.t0 = 0
    def process(self, frequency, nSamples):
        t = self.t0 + np.arange(nSamples).reshape(nSamples,1) / Fs    # Array of time values in seconds since DCO started
        self.t0 += nSamples / Fs                                      # Store the start time of next block
        return np.sin(2*np.pi*frequency*t)

# Create sine wave oscillator: osc
osc = SineWave()

# Main audio processing function. Called every time a block needs processing.
def callback(outdata, nFrames, time, status):
    if status:
        print(status)
    outdata[:] = 0.5 * osc.process(440.0, nFrames)	# Fill output buffer using sine wave oscillator

# OutputStream only generates audio, no audio input
with sd.OutputStream(samplerate=Fs, channels=2, callback=callback):
    time.sleep(duration)                            # Nothing to do but wait. Callback function is automatically called
