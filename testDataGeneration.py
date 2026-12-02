import numpy as np
import matplotlib.pyplot as plt

# Function to add Gaussian noise with a specified SNR
def add_noise_with_snr(signal, snr_db):
    """
    Adds Gaussian noise to a signal to achieve a specified SNR in dB.

    Parameters:
    - signal: Original clean signal.
    - snr_db: Desired Signal-to-Noise Ratio in decibels.

    Returns:
    - noisy_signal: Signal with added noise to achieve the specified SNR.
    """
    # Calculate signal power and convert to dB
    signal_power = np.mean(signal ** 2)
    signal_power_db = 10 * np.log10(signal_power)

    # Calculate noise power from desired SNR and signal power
    noise_power_db = signal_power_db - snr_db
    noise_power = 10 ** (noise_power_db / 10)

    # Generate white Gaussian noise
    noise = np.random.normal(0, np.sqrt(noise_power), len(signal))
    noisy_signal = signal + noise
    return noisy_signal

# Function to add spikes to the signal
def add_spikes(signal, num_spikes, spike_magnitude):
    """
    Adds spikes to the signal.

    Parameters:
    - signal: Original clean signal.
    - num_spikes: Number of spikes to add.
    - spike_magnitude: The magnitude of the spikes.

    Returns:
    - spiky_signal: Signal with added spikes.
    """
    spiky_signal = signal.copy()
    signal_length = len(signal)
    spike_positions = np.random.choice(signal_length, num_spikes, replace=False)
    for pos in spike_positions:
        spiky_signal[pos] += spike_magnitude * np.random.choice([-1, 1])  # Randomly add or subtract spike
    return spiky_signal

# Function to add baseline drift to the signal
def add_baseline_drift(signal, drift_type='linear', amplitude=1.0, frequency=0.001):
    """
    Adds baseline drift to the signal.

    Parameters:
    - signal: Original clean signal.
    - drift_type: Type of drift ('linear' or 'sinusoidal').
    - amplitude: Amplitude of the drift.
    - frequency: Frequency of the sinusoidal drift.

    Returns:
    - drifted_signal: Signal with baseline drift added.
    """
    drifted_signal = signal.copy()
    t = np.arange(len(signal))
    if drift_type == 'linear':
        drift = amplitude * (t / len(signal))
    elif drift_type == 'sinusoidal':
        drift = amplitude * np.sin(2 * np.pi * frequency * t)
    else:
        raise ValueError("Invalid drift_type. Choose 'linear' or 'sinusoidal'.")
    drifted_signal += drift
    return drifted_signal

# Load the file and clean up the data
file_path = '/Users/puneet/Documents/Projects/ECG_BxB_Automation/input/mitdb_101_2_N.txt'
with open(file_path, 'r') as f:
    raw_data = f.readlines()

# Clean the data by removing invalid values
clean_data = []
for line in raw_data:
    try:
        clean_data.append(float(line.strip().replace(',', '')))
    except ValueError:
        continue

# Convert the cleaned data to a numpy array
signal = np.array(clean_data)

# Specified SNR levels in dB
snr_levels_db = [24, 18, 12, 6, 0, -6]  # From high to low SNR

# Apply the function for each SNR level and store the results
noisy_signals = {snr: add_noise_with_snr(signal, snr) for snr in snr_levels_db}

# Create a spiky signal
num_spikes = 10  # Number of spikes to add
spike_magnitude = np.max(np.abs(signal)) * 5  # Spike magnitude relative to signal amplitude
spiky_signal = add_spikes(signal, num_spikes, spike_magnitude)

# Create signals with baseline drift
drifted_signal_linear = add_baseline_drift(signal, drift_type='linear', amplitude=0.5)
drifted_signal_sinusoidal = add_baseline_drift(signal, drift_type='sinusoidal', amplitude=0.5, frequency=0.0005)

# Plot the original signal and modified signals
plt.figure(figsize=(15, 12))

# Plot the original signal
plt.subplot(5, 1, 1)
plt.plot(signal[:10000], label="Original Signal", linewidth=1.5)
plt.title("Original Signal")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

# Plot the spiky signal
plt.subplot(5, 1, 2)
plt.plot(spiky_signal[:10000], label="Signal with Spikes", linewidth=1.5, color='orange')
plt.title("Signal with Spikes")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

# Plot the drifted signals
plt.subplot(5, 1, 3)
plt.plot(drifted_signal_linear[:10000], label="Signal with Linear Baseline Drift", linewidth=1.5, color='green')
plt.title("Signal with Linear Baseline Drift")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.subplot(5, 1, 4)
plt.plot(drifted_signal_sinusoidal[:10000], label="Signal with Sinusoidal Baseline Drift", linewidth=1.5, color='red')
plt.title("Signal with Sinusoidal Baseline Drift")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.subplot(5, 1, 5)
plt.plot(noisy_signals[-6][:10000], label="Noisy Signal (SNR -6 dB)", linewidth=1.5, color='purple')
plt.title("Noisy Signal at -6 dB SNR")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# Save the original signal
np.savetxt('testData/original_signal.txt', signal)

# Save the noisy signals
for snr in snr_levels_db:
    noisy_signal_filename = f'testData/noisy_signal_SNR_{snr}.txt'
    np.savetxt(noisy_signal_filename, noisy_signals[snr])

# Save the spiky signal
np.savetxt('testData/spiky_signal.txt', spiky_signal)

# Save the signals with baseline drift
np.savetxt('testData/drifted_signal_linear.txt', drifted_signal_linear)
np.savetxt('testData/drifted_signal_sinusoidal.txt', drifted_signal_sinusoidal)

