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

---

# Architecture Overview

The solution follows a batch-processing architecture designed for secure healthcare data handling.

## Workflow

Input DICOM Files
↓
DICOM De-identification
↓
Sanitized DICOM Files

Input PDF Reports
↓
PDF De-identification
↓
Sanitized PDF Reports

Metadata Extraction
↓
SQLite Database

Logging
↓
Pipeline Monitoring

Docker Container
↓
Portable Deployment

### Components

#### DICOM Processor

Responsible for:

* Reading DICOM files
* Removing PHI metadata
* Regenerating UIDs
* Saving sanitized files

#### PDF Processor

Responsible for:

* Reading PDF reports
* Detecting sensitive fields
* Redacting PHI values
* Saving sanitized reports

#### Metadata Database

Stores non-PHI metadata including:

* Modality
* Manufacturer
* Body Part Examined
* Image Dimensions

#### Logging Layer

Tracks:

* Successful processing
* Failed processing
* Pipeline execution summary

#### Docker Layer

Provides a portable and reproducible execution environment.

---

# Configuration Explanation

The current implementation uses local project directories:

* input/dicoms
* input/pdfs
* output/sanitized_dicoms
* output/sanitized_pdfs
* metadata/metadata.db
* logs/pipeline.log

For production environments these paths should be externalized using:

* Environment Variables
* Configuration Files
* Secret Managers

Example:

INPUT_DICOM_DIR=/data/dicoms

INPUT_PDF_DIR=/data/pdfs

OUTPUT_DIR=/data/output

This approach enables deployment across different environments without modifying source code.

---

# Design Decisions and Trade-offs

## Why pydicom?

pydicom is the industry-standard Python library for DICOM processing and provides direct access to DICOM metadata.

### Trade-off

Simple implementation but not optimized for distributed processing of extremely large datasets.

---

## Why PyMuPDF?

PyMuPDF provides reliable PDF parsing and redaction capabilities.

### Trade-off

Redaction is layout-dependent and may require customization for reports with different templates.

---

## Why SQLite?

SQLite is lightweight and requires no additional infrastructure.

### Trade-off

Suitable for challenge-scale datasets but not ideal for highly concurrent production workloads.

---

## Why Docker?

Docker ensures consistent execution across environments and simplifies deployment.

### Trade-off

Slightly larger storage footprint due to container images.

---

# Monitoring and Observability

The pipeline implements structured logging to monitor execution health.

The following information is recorded:

* Processed files
* Failed files
* Error messages
* Execution summaries

Logs are stored in:

logs/pipeline.log

Benefits include:

* Easier troubleshooting
* Auditability
* Operational visibility

For production deployments this can be extended using:

* Prometheus
* Grafana
* ELK Stack
* Cloud Monitoring Services

---

# Optimal System Resource Usage

The pipeline is designed as a batch-processing workflow.

Resource optimization strategies include:

* Processing files one at a time
* Releasing file handles after processing
* Using lightweight SQLite storage
* Avoiding unnecessary in-memory copies
* Using Docker's minimal Python base image

These decisions help reduce memory usage and improve scalability.

---

# Target Storage Strategy

Sanitized outputs are written to:

* output/sanitized_dicoms
* output/sanitized_pdfs

These directories represent the target storage location for the challenge.

In production, the same mechanism can be extended to:

* AWS S3
* Azure Blob Storage
* Google Cloud Storage
* Enterprise Object Storage

This separation ensures raw files remain isolated from sanitized outputs.

---

# Multi-Developer Git Workflow

For a production healthcare pipeline, GitFlow is the recommended workflow.

## Branch Structure

main

develop

feature/*

release/*

hotfix/*

## Rationale

### main

Contains production-ready code only.

### develop

Integration branch for completed features.

### feature/*

Used by individual developers for new functionality.

### release/*

Used for testing and preparing production releases.

### hotfix/*

Used to address urgent production issues.

## Benefits

* Supports multiple developers
* Reduces merge conflicts
* Provides safer releases
* Improves traceability and auditability

These characteristics are particularly important for regulated healthcare systems where stability and change control are critical.
