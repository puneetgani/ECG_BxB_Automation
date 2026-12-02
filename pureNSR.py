import os
import urllib.request
from tqdm import tqdm
from bs4 import BeautifulSoup as BSoup

def download_mitdb():
    """Download specific MIT-BIH data files (atr, dat, hea) from PhysioNet."""
    extensions = ['atr', 'dat', 'hea']  # File extensions to download
    base_url = 'https://www.physionet.org/physiobank/database/mitdb/'
    # Directory to save the downloaded files
    savedir = 'mitdb/pureNSR'
    if not os.path.exists(savedir):
        os.makedirs(savedir)
    
    # List of specific records to download
    selected_records = [
        '100', '101', '103', '105', '108', '109', '111', '112', '113', '115',
        '116', '117', '118', '121', '122', '123', '212'
    ]
    
    # Template for saving filenames locally
    savename = os.path.join(savedir, '{}.{}')
    
    print(f"Found {len(selected_records)} records to download.")
    
    # Download each file (atr, dat, hea) for every record in the selected list
    for data_id in tqdm(selected_records, desc="Downloading MIT-BIH files"):
        for ext in extensions:
            webpath = base_url + f'{data_id}.{ext}'
            filepath = savename.format(data_id, ext)
            # Check if the file already exists to avoid re-downloading
            if os.path.exists(filepath):
                print(f"File {filepath} already exists. Skipping.")
                continue
            try:
                with urllib.request.urlopen(webpath) as response, open(filepath, 'wb') as out_file:
                    out_file.write(response.read())
            except Exception as e:
                print(f"Failed to download {webpath}: {e}")
    print(f'Downloaded files for {len(selected_records)} records.')
    return selected_records  # Return the list of downloaded record IDs

# Run the download process for specific records
if __name__ == '__main__':
    download_mitdb()