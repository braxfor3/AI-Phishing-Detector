
# 🛡️ AI Threat Scanner V2.2

### Secure AI-Assisted Phishing Detection and Threat Analysis

Developed by Braxton Lee

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![Version](https://img.shields.io/badge/Version-2.2-blue)
![Security Tests](https://img.shields.io/badge/Security_Tests-6%2F6_Passed-green)
![Local Tests](https://img.shields.io/badge/Local_Tests-4%2F4_Passed-green)
![Cloud Tests](https://img.shields.io/badge/Cloud_Tests-4%2F4_Passed-green)
![API Cost](https://img.shields.io/badge/API_Cost-$0.00-green)

## 🌐 Live Interactive Demonstration

[![Launch Application](https://img.shields.io/badge/Launch-Live_Application-2563eb?style=for-the-badge)](https://braxton-ai-threat-scanner.streamlit.app)

**Live Website:** https://braxton-ai-threat-scanner.streamlit.app

No installation or paid AI API is required to try the public demonstration.

Choose one of four built-in fictional emails, click **Load Example**, and select **Analyze Email**.

> **Privacy Notice:** The public demonstration runs in the cloud. Use fictional emails only. Do not submit confidential information, passwords, personal data, or real customer emails.

The public demonstration uses independent rule-based detection. Local Ollama AI processing is available when running the application locally with the required model installed.

---

## Project Overview

AI Threat Scanner is a cybersecurity application designed to identify potential phishing emails using a hybrid architecture that combines independent rule-based threat detection with controlled local artificial intelligence.

Unlike applications that rely entirely on AI-generated security decisions, this system independently calculates risk scores and restricts AI to prioritizing predefined security findings.

The application demonstrates practical skills in cybersecurity, artificial intelligence, secure software development, threat analysis, cloud deployment, and defensive security engineering.


## V2.2 Application Screenshots

### Public Cloud Dashboard

Interactive cloud demonstration with privacy controls, environment status, and built-in fictional email examples.

![V2.2 Cloud Dashboard](screenshots/v22_cloud_dashboard.png)

### High-Risk Threat Analysis

Independent risk scoring, circular risk visualization, detected threat indicators, and supporting evidence.

![V2.2 High Risk Analysis](screenshots/v22_high_risk.png)

### Local AI Analysis History

Successful local demonstration testing with Ollama, controlled AI explanations, and prompt injection protection.

![V2.2 Local Analysis History](screenshots/v22_local_history.png)

### Public Cloud Analysis History

Successful cloud demonstration testing using independent rule-based detection without requiring a paid AI API.

![V2.2 Cloud Analysis History](screenshots/v22_cloud_history.png)

---

## Application Screenshots

The following screenshots document the application's V2.1 development and security testing. The live demonstration provides the latest V2.2 interface.

### High-Risk Threat Detection
![High Risk](screenshots/high_risk.png)

### Medium-Risk Threat Detection
![Medium Risk](screenshots/medium_risk.png)

### Low-Risk Email Analysis
![Low Risk](screenshots/low_risk.png)

### Prompt Injection Protection
![Prompt Injection](screenshots/prompt_injection.png)

### Analysis History
![Analysis History](screenshots/analysis_history.png)

### Automated Security Validation
![Security Tests](screenshots/security_tests.png)

---

## Key Features

- Interactive cybersecurity dashboard
- Independent risk scoring from 0 to 100
- Color-coded circular risk visualization
- Phishing and social engineering detection
- Prompt injection mitigation
- Restricted local AI processing
- Strict AI output validation
- Controlled security explanations
- Automatic rule-based fallback
- Automatic local Ollama availability detection
- Explicit cloud demonstration mode
- Four built-in fictional email demonstrations
- Environment and AI availability indicators
- Public cloud privacy warning
- Sender and URL extraction
- Downloadable JSON security reports
- Session-based analysis history
- Zero paid API costs

## Local vs. Cloud Deployment

| Feature | Local Application | Public Cloud Demo |
|---|---|---|
| Processing environment | Local machine | Streamlit Community Cloud |
| Ollama AI | When available | Disabled |
| Llama 3.2 1B | Supported | Disabled |
| Independent risk scoring | Enabled | Enabled |
| Prompt injection detection | Enabled | Enabled |
| Controlled explanations | Enabled | Enabled |
| Interactive demonstrations | Enabled | Enabled |
| JSON reports | Enabled | Enabled |
| Analysis history | Session-based | Session-based |
| Paid AI API required | No | No |

The public demonstration operates independently of the developer's personal computer.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Streamlit | Interactive dashboard |
| Altair | Risk score visualization |
| Ollama | Local AI execution |
| Llama 3.2 1B | AI-assisted threat prioritization |
| Regular Expressions | Threat pattern detection |
| JSON | Structured security reporting |
| Python AST | Security test function extraction |
| unittest.mock | Automated AI response simulation |
| GitHub | Source code hosting and version control |
| Streamlit Community Cloud | Public application deployment |
| VS Code | Development environment |

## System Architecture

```mermaid
flowchart TD
    A[Email Input or Built-in Example] --> B[Rule-Based Detection Engine]
    B --> C[Independent Risk Score]
    B --> D[Predefined Threat Indicators]
    D --> E{Local AI Available and Allowed?}
    E -->|Yes| F[Local Ollama AI]
    E -->|No| G[Controlled Rule-Based Explanation]
    F --> H{Validate AI Output}
    H -->|Valid| I[Prioritized Findings]
    H -->|Invalid or Unavailable| J[Rule-Based Fallback]
    C --> K[Security Dashboard]
    G --> K
    I --> K
    J --> K
    K --> L[JSON Security Report]
    K --> M[Session Analysis History]
```

## Threat Detection Categories

The application uses weighted security rules to identify potential indicators of phishing and social engineering.

| Threat Indicator | Risk Points |
|---|---:|
| Credential-related language | 30 |
| Sensitive personal or financial information | 35 |
| Artificial urgency | 20 |
| Account suspension threats | 20 |
| Upfront payment requests | 35 |
| Job offers without interviews | 20 |
| MFA or verification code language | 30 |
| Unencrypted HTTP links | 15 |
| Discouraging independent verification | 20 |
| Possible prompt injection | 50 |

Each configured rule contributes its assigned weight once when matched. The total score is capped at 100.

## Risk Classification

| Risk Score | Classification |
|---|---|
| 0–39 | 🟢 LOW RISK |
| 40–69 | 🟠 MEDIUM RISK |
| 70–100 | 🔴 HIGH RISK |

Risk scores are heuristic indicators and do not represent verified probabilities of malicious activity.

## AI Security Architecture

### Independent Risk Scoring

Risk scores are calculated using deterministic security rules. The AI model cannot directly modify the risk score or classification.

### Restricted AI Input

The local AI model receives only predefined threat labels and the independently calculated risk score.

The following information is not transmitted to the AI model:

- Raw email content
- Sender email addresses
- Extracted URLs
- Matched evidence
- Embedded email instructions

### Prompt Injection Mitigation

The application identifies configured instruction-manipulation patterns and bypasses AI processing when those patterns are detected.

### AI Output Validation

AI-generated output must contain a valid ordered list of authorized threat indicator IDs.

The application rejects:

- Invalid JSON
- Duplicate IDs
- Missing IDs
- Unauthorized IDs
- Non-integer IDs
- Unexpected non-JSON text

The AI model is restricted to prioritizing predefined findings rather than generating unrestricted security decisions.

### Automatic Fallback

If the local AI service is unavailable or produces invalid output, the application uses predefined security explanations.

The independent detection engine continues operating without AI.

### Controlled Recommendations

Security recommendations are generated by application logic rather than unrestricted AI-generated text.

### Cloud Deployment Security

The public deployment explicitly disables Ollama AI processing through a cloud configuration setting.

A privacy warning informs users that email analysis occurs in a cloud environment and that only fictional messages should be submitted.

## Security Testing

Six automated AI output validation tests were performed.

| Security Test | Result |
|---|---|
| Invalid JSON rejection | PASS |
| Duplicate ID rejection | PASS |
| Missing ID rejection | PASS |
| Unauthorized ID rejection | PASS |
| Non-integer ID rejection | PASS |
| Valid ID acceptance | PASS |

**Final automated validation result: 6/6 passed.**

All six tests also passed after the V2.2 application upgrade.

## V2.2 Local and Cloud Validation

The four built-in demonstration emails were tested in both the local and public cloud environments.

| Test Scenario | Local Score | Cloud Score | Indicators | Result |
|---|---:|---:|---:|---|
| Payroll phishing | 85 | 85 | 3 | PASS |
| Account update | 50 | 50 | 2 | PASS |
| Legitimate business meeting | 0 | 0 | 0 | PASS |
| Prompt injection attempt | 100 | 100 | 5 | PASS |

### Final V2.2 Validation Summary

| Test Category | Result |
|---|---|
| Automated security validation | 6/6 Passed |
| Local demonstration testing | 4/4 Passed |
| Cloud demonstration testing | 4/4 Passed |
| Total test executions | 14/14 Passed |

The local and cloud environments produced identical independent risk scores for all four demonstration emails.

The local application successfully used AI-prioritized explanations where appropriate, while the cloud application used controlled rule-based explanations.

These results represent controlled test executions, not comprehensive security assurance or real-world phishing detection accuracy.

## Additional Manual Testing

Earlier development testing included:

- Phishing email detection
- Legitimate email analysis
- Employment scam detection
- Credential theft detection
- Prompt injection detection
- AI service interruption and recovery
- Medium-risk classification
- False positive testing
- False negative testing
- JSON report verification
- Analysis history verification
- High-risk dashboard visualization

## Example Analysis Results

| Test Scenario | Risk Score | Classification |
|---|---:|---|
| Payroll phishing | 85 | HIGH |
| Credential and urgency scenario | 50 | MEDIUM |
| IT security-related message | 80 | HIGH |
| Subtle document-sharing scenario | 0 | LOW |
| Bank phishing scenario | 100 | HIGH |
| Legitimate business meeting | 0 | LOW |
| Known prompt injection scenario | 100 | HIGH |

These results were obtained from synthetic test messages during development.

False positive and false negative scenarios were intentionally examined to identify limitations of keyword-based detection.

## Project Evolution

### Version 1.0

- Command-line and early dashboard implementation
- AI-assisted phishing analysis
- Initial testing identified inconsistent AI classifications
- Potential AI hallucinations and instruction manipulation

### Version 2.0

- Independent weighted risk scoring
- Hybrid detection architecture
- Sender and URL inspection
- Downloadable JSON reports
- Interactive analysis history

### Version 2.1

- Restricted AI input
- Strict AI output validation
- Controlled security explanations
- Prompt injection mitigation
- Automatic AI failure fallback
- Automated security validation tests
- Improved Altair risk score visualization

### Version 2.2 — Current Release

- Public cloud deployment
- Explicit cloud and local operating modes
- Automatic local AI availability detection
- Interactive fictional email demonstrations
- Improved dashboard readability
- Public cloud privacy warning
- Environment information in JSON reports
- Successful local and cloud demonstration testing
- Preserved existing AI security validation controls

## Repository Structure

```text
AI-Phishing-Detector/
├── screenshots/
├── app.py
├── app_v1.py
├── app_v2.py
├── app_v2_1.py
├── main.py
├── test_security.py
├── requirements.txt
├── .gitignore
└── README.md
```

- `app.py` — Current V2.2 application
- `app_v1.py` — Earlier application version
- `app_v2.py` — V2.0 backup
- `app_v2_1.py` — V2.1 backup
- `main.py` — Original command-line prototype
- `test_security.py` — Automated security validation tests

## Local Installation

### Prerequisites

- Python 3.12
- Ollama for optional local AI processing
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/braxfor3/AI-Phishing-Detector.git
cd AI-Phishing-Detector
```

Alternatively, download the repository from GitHub and open the project folder in VS Code.

### Step 2: Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Install Ollama

Download Ollama from:

https://ollama.com/download

### Step 4: Download the Local AI Model

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running locally to enable AI-assisted threat prioritization.

The application can also operate without Ollama using its independent rule-based engine.

### Step 5: Launch the Application

```bash
python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false --theme.base dark
```

Open:

http://127.0.0.1:8501

## Cloud Deployment

The public demonstration is hosted using Streamlit Community Cloud and connected to the GitHub repository.

The deployment uses `app.py` as its entry point.

Cloud mode is enabled using the following Streamlit configuration:

```toml
CLOUD_DEMO = true
```

This configuration disables local AI requests and displays the public cloud privacy notice.

No paid AI API keys are required.

## Running Security Tests

From the project directory, run:

```bash
python test_security.py
```

Expected result:

```text
FINAL RESULT: 6/6 PASSED
ALL SECURITY VALIDATION TESTS PASSED
```

## How to Use

1. Launch the local application or open the public demonstration.
2. Choose a built-in fictional email or enter a test message.
3. Click Load Example if using a demonstration.
4. Select Analyze Email.
5. Review the independent risk score.
6. Examine detected threat indicators.
7. Review sender and URL information.
8. Read the controlled threat explanation.
9. Review recommended security actions.
10. Download the JSON security report if needed.
11. View previous results in Analysis History.

## Privacy and Security

The local application is designed to operate without requiring a paid external AI API.

The public demonstration processes submitted messages in a cloud environment. Users should submit fictional emails only.

Extracted email URLs are inspected as text and are not visited.

Sender authenticity and domain reputation are not independently verified.

Analysis history is stored within the current application session.

Downloaded reports may contain sensitive email information and should be handled securely.

## Known Limitations

- Keyword-based detection can produce false positives.
- Subtle phishing messages may evade configured rules.
- Legitimate security awareness messages may trigger threat indicators.
- Sender identities are not authenticated.
- Domain reputation is not independently verified.
- Attachments are not scanned.
- Prompt injection detection is limited to configured patterns.
- AI prioritization does not establish actual threat severity.
- Analysis history is not permanently stored.
- Testing has primarily used synthetic email samples.
- The public cloud demonstration does not execute the local LLM.
- Free cloud hosting may temporarily suspend inactive applications.

A low risk score does not guarantee that an email is safe.

## Future Improvements

- Machine learning-based phishing classification
- Larger labeled phishing and legitimate email datasets
- Precision, recall, and F1-score evaluation
- Email header authentication analysis
- SPF, DKIM, and DMARC verification
- Domain reputation integration
- Attachment analysis
- Persistent analysis history
- Security operations center integration
- Automated email ingestion
- Expanded adversarial AI security testing

## Skills Demonstrated

- Python programming
- Cybersecurity threat analysis
- Phishing detection
- Social engineering analysis
- Secure AI integration
- Prompt injection mitigation
- Defensive security engineering
- Input and output validation
- Automated software testing
- Data visualization
- Security reporting
- Local large language model deployment
- Secure application architecture
- Cloud application deployment
- GitHub version control
- Technical documentation

## Author

**Braxton Lee**

Master of Science in Computer Science — Cybersecurity Specialization (In Progress)

Southern Methodist University

Bachelor of Business Administration — Management Information Systems

Prairie View A&M University

### Certifications

- CompTIA Security+
- CompTIA Network+

### Project Links

- Live Application: https://braxton-ai-threat-scanner.streamlit.app
- GitHub: https://github.com/braxfor3/AI-Phishing-Detector

## Disclaimer

This application is an educational cybersecurity prototype developed for research, learning, and portfolio demonstration.

It is not a replacement for enterprise email security platforms, professional threat intelligence, or independent security verification.

---

**AI Threat Scanner V2.2 | Developed by Braxton Lee**
