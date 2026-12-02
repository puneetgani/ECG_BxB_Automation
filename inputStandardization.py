import argparse
import os
import numpy as np
from scipy.signal import resample

# Define the chunk duration as a constant
DURATION_PER_CHUNK = 30  # seconds

def identify_sampling_rate(signal_data):
    """
    Identify the sampling rate of a signal.

    Parameters:
    - signal_data: array-like, the signal data samples.

    Returns:
    - sampling_rate: float, sampling rate in Hz.
    """
    num_samples = len(signal_data)
    sampling_rate = num_samples / DURATION_PER_CHUNK
    return sampling_rate

def resample_to_512hz(signal_data):
    """
    Resample a signal to 512 Hz over the given chunk duration.

    Parameters:
    - signal_data: array-like, the signal data samples.

    Returns:
    - resampled_signal: array-like, the resampled signal data.
    """
    desired_sampling_rate = 512  # Hz
    desired_num_samples = int(desired_sampling_rate * DURATION_PER_CHUNK)
    resampled_signal = resample(signal_data, desired_num_samples)
    return resampled_signal

def normalize_signal(signal_data):
    """
    Normalize signal data between -1 and 1.

    Parameters:
    - signal_data: array-like, the signal data samples.

    Returns:
    - normalized_signal: array-like, the normalized signal data.
    """
    max_abs_value = np.max(np.abs(signal_data))
    if max_abs_value == 0:
        return signal_data  # Avoid division by zero
    normalized_signal = signal_data / max_abs_value
    return normalized_signal

def process_file(file_path, output_dir):
    """
    Process a single file: identify sampling rate, resample, and normalize.

    Parameters:
    - file_path: str, path to the input file.
    - output_dir: str, directory to save the processed file.
    """
    # Load the signal data
    try:
        signal_data = np.loadtxt(file_path)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return

    # Identify the current sampling rate
    current_sampling_rate = identify_sampling_rate(signal_data)
    print(f"Processing '{file_path}':")
    print(f"  Current sampling rate: {current_sampling_rate:.2f} Hz")

    # Resample the signal to 512 Hz
    resampled_signal = resample_to_512hz(signal_data)
    print(f"  Resampled signal length: {len(resampled_signal)} samples")

    # Normalize the data between -1 and 1
    normalized_signal = normalize_signal(resampled_signal)
    print(f"  Normalized signal between {normalized_signal.min()} and {normalized_signal.max()}")

    # Construct the new filename with the chunk number
    base_name = os.path.basename(file_path)
    name_without_ext, ext = os.path.splitext(base_name)
    parts = name_without_ext.split('_')
    if len(parts) >= 4:
        # Extract starting time
        start_time_str = parts[2]
        # Parse HHMMSS
        try:
            hours = int(start_time_str[0:2])
            minutes = int(start_time_str[2:4])
            seconds = int(start_time_str[4:6])
            total_seconds = hours * 3600 + minutes * 60 + seconds
            # Calculate chunk number
            chunk_number = int(total_seconds / DURATION_PER_CHUNK) + 1
        except ValueError:
            print(f"Error parsing time from filename '{base_name}'")
            chunk_number = 1  # default
        new_base_name = f"{parts[0]}_{parts[1]}_{chunk_number}_{parts[3]}{ext}"
    else:
        # Handle cases where the filename doesn't match expected pattern
        print(f"Filename '{base_name}' does not match expected pattern. Using default chunk number.")
        chunk_number = 1
        new_base_name = f"{name_without_ext}_{chunk_number}{ext}"
    output_file = os.path.join(output_dir, new_base_name)

    # Save the processed data, adding a comma after each value
    with open(output_file, 'w') as f:
        for value in normalized_signal:
            f.write(f'{value},\n')
    print(f"  Saved processed data to '{output_file}'\n")

def main():
    parser = argparse.ArgumentParser(description="Process signal files by resampling to 512 Hz and normalizing.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-d', '--directory', help='Input directory containing signal files')
    group.add_argument('-f', '--file', help='Single signal file to process')
    parser.add_argument('-o', '--output', help='Output directory to save processed files', default='processed_output')

    args = parser.parse_args()

    # Ensure output directory exists
    os.makedirs(args.output, exist_ok=True)

    if args.directory:
        # Process all files in the directory
        for filename in sorted(os.listdir(args.directory)):
            file_path = os.path.join(args.directory, filename)
            if os.path.isfile(file_path):
                process_file(file_path, args.output)
    elif args.file:
        # Process the single file
        process_file(args.file, args.output)

if __name__ == "__main__":
    main()