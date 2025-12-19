from defense.defense_engine import decide_defense_action

def run_tests():
    tests = [
        ("LOW RISK", 0.12, False, "ALLOW"),
        ("MEDIUM RISK", 0.55, False, "WARN"),
        ("HIGH RISK", 0.92, False, "QUARANTINE"),
        ("HIGH RISK OVERRIDE", 0.92, True, "ALLOW_OVERRIDE"),
    ]

    for name, score, override, expected in tests:
        result = {
            "confidence (%)": score * 100
        }
        decision = decide_defense_action(result, override)
        status = "PASS" if decision["action"] == expected else "FAIL"
        print(f"{name}: Expected={expected}, Got={decision['action']} → {status}")

if __name__ == "__main__":
    run_tests()
