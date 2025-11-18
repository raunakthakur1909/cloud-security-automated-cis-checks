# 🔒 Cloud Security & Privacy – Automated CIS Benchmark Checks (AWS Security Hub)

## 📌 Project Overview

This project demonstrates how to:
1. **Enable AWS Security Hub**
2. **Activate CIS AWS Foundations Benchmark**
3. **Identify failed CIS controls**
4. **Remediate one failed check (manual or automated)**
5. **Provide a demo video and GitHub code**

This project uses AWS services such as:
- AWS Security Hub  
- CIS Foundations Benchmark  
- AWS CloudTrail  
- AWS IAM  
- AWS Config  
- (Optional) Lambda auto-remediation  

---

## 📁 Repository Structure

├── infra/ # Infrastructure-as-code (Terraform / CloudFormation)
├── lambda/ # Lambda functions for auto-remediation (optional)
├── scripts/ # Helper automation scripts
├── docs/ # Screenshots, docs, and report templates
├── examples/ # Sample output files
└── README.md # Project documentation

yaml
Copy code

---

## 🚀 Getting Started

### **1. Enable Security Hub**

Go to AWS Console → **Security Hub** → *Enable Security Hub*.

---

### **2. Enable CIS AWS Foundation Benchmark**

Navigate to:

**Security Hub → Security Standards → CIS AWS Foundations Benchmark → Enable**

AWS will start evaluating CIS security controls.  
This takes **5–10 minutes**.

---

## Identify Failed Checks

Go to:

Security Hub → Findings
Filter:

Compliance Status: FAILED

Standard: CIS AWS Foundations Benchmark

yaml
Copy code

You will see a list of failed controls.

---

# Remediation of One Failed CIS Check  
## Selected CIS Check: **Ensure CloudTrail is enabled (CIS 2.1)**

### **Problem:**  
The AWS account does not have a CloudTrail trail enabled to log API activities.

### **Fix Steps:**

1. Go to AWS Console → **CloudTrail**
2. Click **Create Trail**
3. Settings:
   - Apply trail to **All Regions**
   - Enable **Log file validation**
   - Store logs in an existing or new S3 bucket
4. Click **Create Trail**
5. Go back to **Security Hub** → the finding will become **PASSED** after 10 minutes.

---

## Screenshots (Add Yours Here)

### **Before Remediation (FAILED):**
*Add screenshot inside docs/ folder and update below*


markdown
Copy code

### **After Remediation (PASSED):**

yaml
Copy code

---

# Optional: Auto-Remediation Using Lambda

Inside the `lambda/` folder is a ready-to-use script that automatically remediates findings triggered via EventBridge rules.

Basic flow:

Security Hub Finding → EventBridge Rule → Lambda Function → Fix Issue Automatically

yaml
Copy code

You can deploy this using the templates inside `infra/`.

---

# Demo Video (YouTube)

 **YouTube Project Demo:**  
 *(Add your uploaded video link here)*

---

# Conclusion

In this project, we successfully:

✔ Enabled AWS Security Hub  
✔ Enabled CIS Benchmark checks  
✔ Identified failed CIS controls  
✔ Remediated one failed control (CIS 2.1 – CloudTrail enabled)  
✔ Optionally implemented auto-remediation using Lambda  
✔ Provided documentation, demo video, and GitHub repo  

This completes the Cloud Security & Privacy assignment.

---

# Author

**raunakthakur1909**  
Cloud Security & Automation Enthusiast  