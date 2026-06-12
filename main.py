import os

print("Starting DICOM processing...")
os.system("python src/dicom_processor.py")

print("\nStarting PDF processing...")
os.system("python src/pdf_processor.py")

print("\nPipeline completed successfully!")