import sounddevice as sd

print("Available audio devices:")
print(sd.query_devices())

# List all audio devices available with index numbers. > and < indicate default in and out.
# To change to a non-default device, add devices in Stream constructor. E.g. to use
# device 1 for input and device 8 for output:

# with sd.Stream(samplerate=Fs, channels=2, callback=callback, device=(1,8)):
