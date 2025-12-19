from defense.attachment_defense import attachment_defense_action


def run_attachment_tests():
    print("\n=== ATTACHMENT DEFENSE TEST ===\n")

    test_cases = [
        {
            "name": "SAFE PDF",
            "file": "invoice.pdf",
            "risk": 0.1,
            "expected": "ALLOW"
        },
        {
            "name": "SUSPICIOUS ZIP",
            "file": "documents.zip",
            "risk": 0.45,
            "expected": "WARN"
        },
        {
            "name": "DANGEROUS EXE",
            "file": "update.exe",
            "risk": 0.92,
            "expected": "QUARANTINE"
        },
        {
            "name": "USER OVERRIDE EXE",
            "file": "update.exe",
            "risk": 0.92,
            "override": True,
            "expected": "ALLOW_OVERRIDE"
        }
    ]

    for t in test_cases:
        result = attachment_defense_action(
            filename=t["file"],
            attachment_risk=t["risk"],
            user_override=t.get("override", False)
        )

        status = "✅ PASS" if result["action"] == t["expected"] else "❌ FAIL"

        print(f"{t['name']}")
        print(f"File      : {t['file']}")
        print(f"Risk      : {t['risk']}")
        print(f"Expected  : {t['expected']}")
        print(f"Got       : {result['action']}")
        print(f"Result    : {status}")
        print("-" * 50)


if __name__ == "__main__":
    run_attachment_tests()
