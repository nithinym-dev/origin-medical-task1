import sqlite3
import logging
import os
import pydicom
from pydicom.uid import generate_uid

input_folder = "input/dicoms"
output_folder = "output/sanitized_dicoms"

# PHI tags
tags_to_remove = [
    "PatientName",
    "PatientID",
    "PatientBirthDate",
    "PatientSex",
    "PatientAge",
    "InstitutionName",
    "InstitutionAddress",
    "ReferringPhysicianName",
    "ReferringPhysicianAddress",
    "AccessionNumber"
]


# Create database
conn = sqlite3.connect("metadata/metadata.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS dicom_metadata (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    modality TEXT,
    rows INTEGER,
    columns INTEGER,
    manufacturer TEXT,
    body_part TEXT
)
""")

conn.commit()

import os

os.makedirs("logs", exist_ok=True)
os.makedirs("metadata", exist_ok=True)
os.makedirs("output/sanitized_dicoms", exist_ok=True)
os.makedirs("output/sanitized_pdfs", exist_ok=True)

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


success_count = 0
failure_count = 0

for filename in os.listdir(input_folder):

    if not filename.endswith(".dcm"):
        continue

    try:
        file_path = os.path.join(input_folder, filename)

        ds = pydicom.dcmread(file_path)

        filename_db = filename
        modality = ds.get("Modality", "")
        rows = ds.get("Rows", 0)
        columns = ds.get("Columns", 0)
        manufacturer = ds.get("Manufacturer", "")
        body_part = ds.get("BodyPartExamined", "")

        cursor.execute("""
        INSERT INTO dicom_metadata
        (filename, modality, rows, columns, manufacturer, body_part)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
        filename_db,
        modality,
        rows,
        columns,
        manufacturer,
        body_part
        ))

        
        # Remove PHI
        for tag in tags_to_remove:
            if tag in ds:
                del ds[tag]

        ds.StudyInstanceUID = generate_uid()
        ds.SeriesInstanceUID = generate_uid()
        ds.SOPInstanceUID = generate_uid()

        pixel_array = ds.pixel_array.copy()
        rows = ds.Rows

        pixel_array[int(rows * 0.8):rows, :] = 0

        ds.PixelData = pixel_array.tobytes()

        
        output_path = os.path.join(output_folder, filename)

        ds.save_as(output_path)

        logging.info(f"Processed successfully: {filename}")

        success_count += 1

        print(f"Processed: {filename}")

    except Exception as e:

        failure_count += 1

        print(f"Failed: {filename}")
        print(e)

        logging.error(f"Failed processing: {filename} - {e}")

print("\n===== SUMMARY =====")
print("Success:", success_count)
print("Failed :", failure_count)

conn.commit()
conn.close()

print("Metadata database created successfully!")