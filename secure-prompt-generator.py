import os
import json
import re
import base64

def read_file(file_path):
    """Read a text file and return stripped content"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File does not exist: {file_path}")
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read().strip()

def normalize_text(raw_content, source_path):
    """Normalize raw text into structured object with metadata"""
    lines = raw_content.splitlines()
    normalized = {
        "raw": raw_content,
        "lines": lines,
        "metadata": {
            "source_path": source_path,
            "length": len(raw_content),
            "line_count": len(lines)
        }
    }
    return normalized

def parse_patterns(input_data):
    """Extract emails and key-value pairs"""
    raw_content = input_data["raw"]
    lines = input_data["lines"]
    
    # Emails
    input_data["emails"] = re.findall(r'\S+@\S+', raw_content)
    
    # Key-Value pairs
    kv_pairs = {}
    for line in lines:
        if ":" in line:
            key, value = line.split(":", 1)
            kv_pairs[key.strip()] = value.strip()
    input_data["kv_pairs"] = kv_pairs
    return input_data

def encode_text(raw_content):
    """Encode text to Base64 string"""
    encoded_bytes = base64.b64encode(raw_content.encode('utf-8'))
    return encoded_bytes.decode('utf-8')

def save_json(data, file_path):
    """Save data object to JSON file with indentation"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        print(f"Data successfully saved to {file_path}")
    except IOError as e:
        print(f"Error saving file: {e}")

# -------------------------------
# Main Execution
# -------------------------------
if __name__ == "__main__":
    
    
    
    # Input file path	||
    input_path = '/users/owner/'
    ###	||	###	||	###
    
    
    # 1. Read raw content
    raw_content = read_file(input_path)
    
    # 2. Normalize
    input_data = normalize_text(raw_content, input_path)
    
    # 3. Parse key patterns
    input_data = parse_patterns(input_data)
    
    # 4. Print summary
    print("Total characters:", input_data["metadata"]["length"])
    print("Total lines:", input_data["metadata"]["line_count"])
    print("Emails found:", input_data.get("emails", []))
    print("Key-Value Pairs:", input_data.get("kv_pairs", {}))
    
    # 5. Persist normalized data
    refactored_file = input_path.replace(".txt", "_refactored.json")
    save_json(input_data, refactored_file)
    
    # 6. Encode raw content
    encoded_string = encode_text(raw_content)
    print(f"\nBase64 Encoded Content:\n{encoded_string}\n")
    
    # 7. Save encoded content as JSON
    encoded_file_path = input_path.replace(".txt", "_encoded.json")
    save_json({"encoded_content": encoded_string}, encoded_file_path)