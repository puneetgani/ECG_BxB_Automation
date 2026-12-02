import pandas as pd
import ast

def classify_annotations(file_path):
    data = {}
    time_chunk_order = []
    
    with open(file_path, 'r') as f:
        current_record = None
        for line in f:
            line = line.strip()
            if not line:
                continue
            # Check if the line is a record ID (does not contain ':')
            if ':' not in line:
                current_record = line
                data[current_record] = {}
                continue
            # Parse the line
            try:
                time_part, rest = line.split(':', 1)
                # Handle cases where annotation or notes contain ':'
                if ':' in rest:
                    annotation_part, notes_part = rest.split(':', 1)
                else:
                    annotation_part = rest
                    notes_part = ''
                # Assign sequential numbers to time chunks if not already assigned
                if time_part not in time_chunk_order:
                    time_chunk_order.append(time_part)
                chunk_number = time_chunk_order.index(time_part) + 1  # Columns start from 1

                annotation = annotation_part.strip()
                notes_str = notes_part.strip()
                # Process notes_str into a list
                notes_list = []
                if notes_str.startswith('[') and notes_str.endswith(']'):
                    try:
                        notes_list = ast.literal_eval(notes_str)
                    except:
                        pass
                elif ':' in notes_str:
                    # The notes field might be like 'multipleNotes:['(N\x00', '(B\x00']'
                    field_name, notes_list_str = notes_str.split(':', 1)
                    notes_list_str = notes_list_str.strip()
                    if notes_list_str.startswith('[') and notes_list_str.endswith(']'):
                        try:
                            notes_list = ast.literal_eval(notes_list_str)
                        except:
                            pass
                # Apply the classification rules
                classification = ''
                if annotation == 'N':
                    classification = 'N'
                elif 'AFIB' in annotation or any('AFIB' in note for note in notes_list):
                    classification = 'A'
                else:
                    classification = 'O'
                # Store the classification in the data dict
                data[current_record][chunk_number] = classification
            except Exception as e:
                # If there is an error parsing the line, skip it
                continue

    # Create DataFrame
    df = pd.DataFrame.from_dict(data, orient='index')
    # Ensure columns are in the correct order
    df = df.reindex(sorted(df.columns), axis=1)
    # Rename columns to be sequential numbers starting from 1
    df.columns = [str(i) for i in range(1, len(df.columns) + 1)]
    return df

# Example usage:
file_path = '/Users/puneet/Documents/Projects/ECG_BxB_Automation/afdb_rhythm.txt'  # Replace with your actual file path
df = classify_annotations(file_path)
print(df)

# Save the DataFrame to a CSV file if needed
df.to_csv('processed_ecg_data_afdb.csv', index_label='record')