from inference.secure_predict import secure_email_check

def run_test():
    result = secure_email_check(
        email_id="E1001",
        subject="Urgent: Verify your PayPal account",
        body="Your account will be suspended. Click the link.",
        urls="http://paypal-secure-login.verify-user.ru/update",
        sender="paypal@secure-login.ru",
        user_override=False
    )

    print("\nFINAL RESULT:")
    for k, v in result.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    run_test()
