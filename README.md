# Origin Medical Research Lab – Role Challenge 1

## Overview

This project implements a medical data de-identification pipeline for DICOM medical imaging files and PDF clinical reports.

The pipeline:

- Removes Protected Health Information (PHI) from DICOM files
- Redacts sensitive patient information from PDF reports
- Extracts useful non-PHI metadata
- Stores metadata in a SQLite database
- Generates processing logs
- Runs inside a Docker container

---

## Objective

Healthcare datasets contain sensitive patient information that must be removed before the data can be used for research, machine learning, or data analysis.

This project automates the de-identification process while preserving useful clinical metadata.

---

## Features

### DICOM De-identification

The following PHI fields are removed:

- Patient Name
- Patient ID
- Patient Birth Date
- Patient Sex
- Patient Age
- Institution Name
- Institution Address
- Referring Physician Name
- Referring Physician Address
- Accession Number

The following identifiers are replaced with newly generated UIDs:

- Study Instance UID
- Series Instance UID
- SOP Instance UID

---

### PDF De-identification

The following patient information is redacted:

- Patient ID
- Patient Name
- Gender
- Age
- GA (Gestational Age)
- BMI

Clinical findings and medical observations remain unchanged.

---

### Metadata Extraction

Non-sensitive metadata is extracted and stored in SQLite:

- File Name
- Modality
- Manufacturer
- Body Part Examined
- Rows
- Columns

---

### Logging

Processing activities are recorded in:

logs/pipeline.log

Information logged:

- Successfully processed files
- Failed files
- Processing summary

---

## Project Structure

```text
origin_medical_task1/
│
├── input/
│   ├── dicoms/
│   └── pdfs/
│
├── output/
│   ├── sanitized_dicoms/
│   └── sanitized_pdfs/
│
├── metadata/
│   └── metadata.db
│
├── logs/
│   └── pipeline.log
│
├── src/
│   ├── dicom_processor.py
│   └── pdf_processor.py
│
├── main.py
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python 3.11
- pydicom
- PyMuPDF (fitz)
- SQLite3
- Docker

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd origin_medical_task1
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running Without Docker

Execute:

```bash
python main.py
```

Expected output:

```text
Starting DICOM processing...

===== SUMMARY =====
Success: 480
Failed : 0

Metadata database created successfully!

Starting PDF processing...

===== PDF SUMMARY =====
Success: 50
Failed : 0

Pipeline completed successfully!
```

---

## Docker Setup

### Build Docker Image

```bash
docker build -t origin-medical .
```

### Run Docker Container

```bash
docker run --rm origin-medical
```

---

## Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "main.py"]
```

---

## Output

### Sanitized DICOM Files

Generated in:

```text
output/sanitized_dicoms/
```

### Sanitized PDF Reports

Generated in:

```text
output/sanitized_pdfs/
```

### Metadata Database

Generated in:

```text
metadata/metadata.db
```

### Logs

Generated in:

```text
logs/pipeline.log
```

---

## Validation

### DICOM Validation

Verified that:

- PHI fields are removed
- UIDs are regenerated
- Images remain readable

### PDF Validation

Verified that:

- Patient identifiers are redacted
- Clinical findings remain intact

### Database Validation

Verified that metadata is successfully stored in SQLite.

---

## Results

Successfully processed:

- 480 DICOM files
- 50 PDF reports

Generated:

- Sanitized DICOM dataset
- Sanitized PDF dataset
- SQLite metadata database
- Processing logs

---

## Author

Nithin Y M

Python Full Stack Developer & Data Analyst

Origin Medical Research Lab – Role Challenge 1 Submission