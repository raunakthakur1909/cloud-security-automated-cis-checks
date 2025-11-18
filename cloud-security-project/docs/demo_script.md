# Demo Video Script - Cloud Security Project

Duration target: 6-10 minutes (professor requested demo link)

1. Intro (20s)
   - "Hi, I'm <Your Name>. This demo shows an AWS Security Hub setup with automated CIS checks and a remediation Lambda."

2. Architecture slide (30s)
   - Show architecture: Security Hub, Findings, EventBridge/Lambda, Remediation actions.

3. Live demo - Security Hub (2 mins)
   - Open AWS Security Hub console.
   - Show CIS results and an example failed control.

4. Trigger finding & remediation (2-3 mins)
   - Show how a failing resource is detected (or simulate by creating a non-compliant resource).
   - Show EventBridge rule that triggers the Lambda.
   - Show Lambda logs (CloudWatch) and the remediation action (e.g., instance stopped).

5. Results & Verification (1 min)
   - Show the finding updated in Security Hub and post-remediation state.

6. Wrap-up (20s)
   - Key takeaways and where the code is in the GitHub repo.

Notes:
- Record screen with voice narration.
- Upload to YouTube as Unlisted and share the link.
