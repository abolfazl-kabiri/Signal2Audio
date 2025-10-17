import numpy as np
from scipy.signal import firwin, lfilter, hilbert
from scipy.io.wavfile import write
from scipy.signal import resample_poly

sample_rate = 480000
output_rate = 48000
bandwidth = 12000

radio_freq = float(input("Enter desired radio frequency in Hz (e.g., 96000): "))
input_signal = np.loadtxt("input.txt")

nyq = sample_rate / 2
low = (radio_freq - bandwidth/2) / nyq
high = (radio_freq + bandwidth/2) / nyq
bp_filter = firwin(numtaps=201, cutoff=[low, high], pass_zero=False)
bandpassed = lfilter(bp_filter, 1.0, input_signal)

analytic_signal = hilbert(bandpassed)
envelope = np.abs(analytic_signal)

lp_filter = firwin(numtaps=101, cutoff=8000/output_rate)
envelope_filtered = lfilter(lp_filter, 1.0, envelope)

decimation_factor = sample_rate // output_rate
downsampled = resample_poly(envelope_filtered, up=1, down=decimation_factor)

normalized = downsampled / np.max(np.abs(downsampled))
write("output.wav", output_rate, normalized.astype(np.float32))
