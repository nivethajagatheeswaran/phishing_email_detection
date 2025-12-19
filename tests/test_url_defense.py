from defense.url_defense import url_defense_action


def run_url_defense_tests():
    print("\n=== URL DEFENSE CORRECTNESS TEST ===\n")

    test_cases = [
        {
            "name": "LEGIT URL",
            "url": "https://accounts.google.com",
            "risk": 0.05,
            "expected": "ALLOW"
        },
        {
            "name": "SUSPICIOUS URL",
            "url": "http://paypal-secure-login.info",
            "risk": 0.45,
            "expected": "WARN"
        },
        {
            "name": "PHISHING URL",
            "url": "http://paypal-secure-login.verify-user.ru/update",
            "risk": 0.92,
            "expected": "QUARANTINE"
        },
        {
            "name": "USER OVERRIDE PHISHING",
            "url": "http://paypal-secure-login.verify-user.ru/update",
            "risk": 0.92,
            "override": True,
            "expected": "ALLOW_OVERRIDE"
        }
    ]

    for test in test_cases:
        result = url_defense_action(
            url=test["url"],
            url_risk=test["risk"],
            user_override=test.get("override", False)
        )

        status = "PASS" if result["action"] == test["expected"] else "FAIL"

        print(f"{test['name']}")
        print(f"URL       : {test['url']}")
        print(f"Risk      : {test['risk']}")
        print(f"Expected  : {test['expected']}")
        print(f"Got       : {result['action']}")
        print(f"Result    : {status}")
        print("-" * 50)


if __name__ == "__main__":
    run_url_defense_tests()
