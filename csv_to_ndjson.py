import csv
import json

input_csv = "input.csv"
output_json = "output.ndjson"

with open(input_csv, mode="r", encoding="utf-8") as csv_file, \
     open(output_json, mode="w", encoding="utf-8") as json_file:
    
    reader = csv.DictReader(csv_file)
    
    for row in reader:
        # Parsujemy JSON ze stringa w kolumnie
        payload_str = row["protopayload_auditlog"]
        
        try:
            payload = json.loads(payload_str)
        except json.JSONDecodeError:
            # jeśli JSON jest niepoprawny (np. podwójne cudzysłowy), spróbuj poprawić
            payload = json.loads(payload_str.replace("'", '"'))
        
        # Budujemy rekord w formacie NDJSON
        record = {
            "timestamp": row["timestamp"],
            "protopayload_auditlog": payload
        }
        
        # Zapisujemy jako JSON w jednej linii
        json_file.write(json.dumps(record) + "\n")

print(f"✅ Plik NDJSON zapisany do: {output_json}")
