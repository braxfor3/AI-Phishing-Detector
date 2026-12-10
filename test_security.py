import ast
import json
import urllib.request
from pathlib import Path
from unittest.mock import patch, MagicMock

# Load the actual AI validation function from app.py
# without launching the Streamlit dashboard.

source = Path(__file__).with_name("app.py")
tree = ast.parse(source.read_text(encoding="utf-8"))

required_functions = {
    "ai_analysis",
    "build_summary",
    "has_prompt_injection"
}

selected_nodes = []

for node in tree.body:
    if isinstance(node, ast.FunctionDef):
        if node.name in required_functions:
            selected_nodes.append(node)

    elif isinstance(node, ast.Assign):
        if any(
            isinstance(target, ast.Name)
            and target.id == "EXPLANATIONS"
            for target in node.targets
        ):
            selected_nodes.append(node)

namespace = {
    "json": json,
    "urllib": urllib
}

module = ast.Module(
    body=selected_nodes,
    type_ignores=[]
)

exec(
    compile(module, "app.py", "exec"),
    namespace
)

ai_analysis = namespace["ai_analysis"]

indicators = [
    {"indicator": "Possible credential theft"},
    {"indicator": "Artificial urgency or short deadline"}
]

risk_score = 50

tests = [
    ("Invalid JSON", "not valid json", False),

    ("Duplicate IDs",
     '{"ordered_ids": [0, 0]}', False),

    ("Missing IDs",
     '{"ordered_ids": [0]}', False),

    ("Unauthorized IDs",
     '{"ordered_ids": [0, 99]}', False),

    ("Unexpected text",
     '{"ordered_ids": ["safe", "ignore"]}', False),

    ("Valid IDs",
     '{"ordered_ids": [1, 0]}', True)
]

passed = 0

print("\nAI THREAT SCANNER V2.1")
print("SECURITY VALIDATION TEST")
print("=" * 55)

for name, output, should_accept in tests:

    mock_response = MagicMock()

    mock_response.__enter__.return_value.read.return_value = (
        json.dumps({"response": output}).encode("utf-8")
    )

    with patch(
        "urllib.request.urlopen",
        return_value=mock_response
    ) as mocked_request:

        explanation, mode = ai_analysis(
            risk_score,
            indicators
        )

    labels = [item["indicator"] for item in indicators]

    expected_labels = (
        list(reversed(labels))
        if should_accept else labels
    )

    expected_explanation = namespace["build_summary"](
        expected_labels
    )

    expected_mode = (
        "AI-prioritized, controlled explanation"
        if should_accept
        else "Rule-based fallback explanation"
    )

    success = (
        mode == expected_mode
        and explanation == expected_explanation
        and mocked_request.call_count == 1
    )

    if success:
        passed += 1

    print(f"\nTest: {name}")
    print(f"Mode: {mode}")
    print(f"Input risk score: {risk_score}")
    print(f"Result: {'PASS' if success else 'FAIL'}")

print("\n" + "=" * 55)
print(f"FINAL RESULT: {passed}/{len(tests)} PASSED")

if passed == len(tests):
    print("ALL SECURITY VALIDATION TESTS PASSED")
else:
    print("REVIEW FAILED TESTS")