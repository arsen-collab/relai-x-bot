"""Read-only check that an X token still works. Never posts.

Makes one GET /2/users/me with the credentials in the environment and
prints which account they belong to. Exit 0 if the token works, 1 if not.
Used by .github/workflows/x_token_check.yml. Prints no secret values.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import x_api  # noqa: E402


def main():
    creds = x_api.get_credentials()
    result = x_api._request("GET", f"{x_api.API}/users/me", creds)
    if "_error" in result:
        print(f"TOKEN NOT WORKING: HTTP {result['_error']}")
        if result["_error"] == 401:
            print("401 means the token or the app keys were rejected. "
                  "Re-authorise the account, do not regenerate the consumer keys.")
        sys.exit(1)
    username = result.get("data", {}).get("username", "?")
    print(f"TOKEN OK: authenticated as @{username}")


if __name__ == "__main__":
    main()
