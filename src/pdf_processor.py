import os
import fitz

input_folder = "input/pdfs"
output_folder = "output/sanitized_pdfs"

os.makedirs(output_folder, exist_ok=True)

success_count = 0
failure_count = 0

LABELS_TO_REDACT = [
    "Patient ID :",
    "Patient Name :",
    "Gender :",
    "Patient Age :",
    "Age :",
    "GA :",
    "BMI :"
]

for filename in os.listdir(input_folder):
    if not filename.endswith(".pdf"):
        continue

    try:
        pdf_path = os.path.join(input_folder, filename)
        doc = fitz.open(pdf_path)

        for page in doc:
            for label in LABELS_TO_REDACT: 
                label_instances = page.search_for(label)  # type: ignore[attr-defined]
                for label_rect in label_instances:    
                    redact_rect = fitz.Rect(
                        label_rect.x1,      
                        label_rect.y0 - 2,  
                        label_rect.x1 + 100,  
                        label_rect.y1 + 2  
                    )      
                    redact_rect = redact_rect & page.rect
                    page.add_redact_annot(
                        redact_rect,
                        fill=(0, 0, 0),  # Black fill
                        text="",
                        text_color=(0, 0, 0)
                    )
            page.apply_redactions()  # type: ignore[attr-defined]

        output_path = os.path.join(output_folder, filename)
        doc.save(output_path, garbage=4, deflate=True)
        doc.close()

        success_count += 1
        print(f"✓ Processed: {filename}")

    except Exception as e:
        failure_count += 1
        print(f"✗ Failed: {filename}")
        print(f"  Error: {e}")

print("\n===== PDF REACTION SUMMARY =====")
print(f"Success: {success_count}")
print(f"Failed : {failure_count}")
print(f"Output : {output_folder}")