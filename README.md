# 🛡️ AI Threat Scanner V2.1

### Secure Local AI-Powered Phishing Detection System

Developed by Braxton Lee

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![Version](https://img.shields.io/badge/Version-2.1-blue)
![Tests](https://img.shields.io/badge/Security_Tests-6%2F6_Passed-green)
![API Cost](https://img.shields.io/badge/API_Cost-$0.00-green)

## Project Overview

AI Threat Scanner is a cybersecurity application designed to identify
potential phishing emails using a hybrid approach that combines
rule-based threat detection with secure local artificial intelligence.

Unlike applications that rely entirely on AI-generated security
decisions, this system independently calculates risk scores and
restricts AI to prioritizing predefined security findings.

The application was developed to demonstrate practical skills in
cybersecurity, artificial intelligence, secure software development,
threat analysis, and defensive security engineering.

## Application Screenshots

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
- Secure local AI processing
- AI output validation
- Controlled security explanations
- Automatic rule-based fallback
- Sender and URL extraction
- Downloadable JSON security reports
- Session-based analysis history
- Zero paid API costs

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive dashboard |
| Altair | Risk score visualization |
| Ollama | Local AI execution |
| Llama 3.2 1B | AI-assisted threat prioritization |
| Regular Expressions | Threat pattern detection |
| JSON | Structured security reporting |
| VS Code | Development environment |

## System Architecture

```mermaid
flowchart TD
    A[Email Input] --> B[Rule-Based Detection Engine]
    B --> C[Independent Risk Score]
    B --> D[Predefined Threat Indicators]
    D --> E{AI Processing Allowed?}
    E -->|Yes| F[Local Ollama AI]
    E -->|No| G[Controlled Explanation]
    F --> H{Validate AI Output}
    H -->|Valid| I[Prioritized Findings]
    H -->|Invalid or Unavailable| J[Rule-Based Fallback]
    C --> K[Security Dashboard]
    G --> K
    I --> K
    J --> K
    K --> L[JSON Security Report]
    K --> M[Analysis History]
```

## Threat Detection Categories

The application uses weighted security rules to identify
potential indicators of phishing and social engineering.

| Threat Indicator | Risk Points |
|---|---:|
| Credential-related language | 30 |
| Sensitive personal or financial information | 35 |
| Artificial urgency | 20 |
| Account suspension threats | 20 |
| Upfront payment requests | 35 |
| Job offers without interviews | 20 |
| MFA or verification code requests | 30 |
| Unencrypted HTTP links | 15 |
| Discouraging independent verification | 20 |
| Possible prompt injection | 50 |

Each configured rule contributes its assigned weight once
when matched. The total score is capped at 100.

## Risk Classification

| Risk Score | Classification |
|---|---|
| 0–39 | 🟢 LOW RISK |
| 40–69 | 🟠 MEDIUM RISK |
| 70–100 | 🔴 HIGH RISK |

Risk scores are heuristic indicators and do not represent
verified probabilities of malicious activity.

## AI Security Architecture

The application implements several defensive controls to
reduce risks associated with AI-powered security tools.

### Independent Risk Scoring

Risk scores are calculated using deterministic security rules.
The AI model cannot directly modify the risk score or classification.

### Restricted AI Input

The local AI model receives only predefined threat labels
and the independently calculated risk score.

The following information is not transmitted to the AI model:

- Raw email content
- Sender email addresses
- Extracted URLs
- Matched evidence
- Embedded email instructions

### Prompt Injection Mitigation

The application identifies configured instruction-manipulation
patterns and bypasses AI processing when those patterns are detected.

### AI Output Validation

AI-generated output must contain a valid ordered list of
authorized threat indicator IDs.

The application rejects:

- Invalid JSON
- Duplicate IDs
- Missing IDs
- Unauthorized IDs
- Unexpected non-JSON text

### Automatic Fallback

If the AI service is unavailable or produces invalid output,
the application automatically uses predefined security explanations.

The independent detection engine continues operating without AI.

### Controlled Recommendations

Security recommendations are generated by application logic,
rather than unrestricted AI-generated text.

## Security Testing

Six automated AI output validation tests were performed.

| Security Test | Result |
|---|---|
| Invalid JSON rejection | PASS |
| Duplicate ID rejection | PASS |
| Missing ID rejection | PASS |
| Unauthorized ID rejection | PASS |
| Unexpected text rejection | PASS |
| Valid ID acceptance | PASS |

**Final automated validation result: 6/6 passed.**

All six tests also passed after the dashboard visualization update.

Additional manual testing included:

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

These results were obtained from synthetic test messages.
They are not a measurement of real-world detection accuracy.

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

## Installation

### Prerequisites

- Python 3.12 or a compatible Python version
- Ollama
- Git (optional)

### Step 1: Clone or Download the Repository

Download this repository from GitHub and open the project
folder in your terminal or VS Code.

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Install Ollama

Download Ollama from:

https://ollama.com/download

### Step 4: Download the Local AI Model

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running locally before using the application.

### Step 5: Launch the Application

```bash
python -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false --theme.base dark
```

Open the following address in your browser:

http://127.0.0.1:8501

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

1. Launch the application.
2. Paste an email into the threat scanner.
3. Select Analyze Email.
4. Review the independent risk score.
5. Examine the detected threat indicators.
6. Review sender and URL information.
7. Read the controlled AI-assisted explanation.
8. Review the recommended security actions.
9. Download the JSON security report if needed.

## Privacy and Security

The application is designed to operate locally without
requiring a paid external AI API.

Extracted email URLs are inspected as text and are not visited.

Sender authenticity and domain reputation are not independently
verified.

Analysis history is stored within the current application session.
Downloaded reports may contain sensitive email information and
should be handled securely.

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
- Software testing
- Data visualization
- Security reporting
- Local large language model deployment
- Secure application architecture

## Author

**Braxton Lee**

Master of Science in Computer Science — Cybersecurity Specialization
(In Progress)

Southern Methodist University

Bachelor of Business Administration — Management Information Systems

Prairie View A&M University

Certifications:

- CompTIA Security+
- CompTIA Network+

## Disclaimer

This application is an educational cybersecurity prototype
developed for research, learning, and portfolio demonstration.

It is not a replacement for enterprise email security platforms,
professional threat intelligence, or independent security verification.

---

**AI Threat Scanner V2.1 | Developed by Braxton Lee**