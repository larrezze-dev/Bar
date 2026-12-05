"""P0-07: probe the RSTAB gRPC API (run with RSTAB's bundled Python).

    "C:\\Program Files\\Dlubal\\RSTAB 9.16\\bin\\python.exe" tests/oracle/probe_api.py

Prints application info and subscription info. Never prints API key values.
"""
import sys
import traceback

from dlubal.api import rstab


def main() -> int:
    try:
        with rstab.Application() as app:
            print("application_info:", app.get_application_info())
            try:
                print("subscription_info:", app.get_subscription_info())
            except Exception as exc:  # noqa: BLE001
                print("subscription_info FAILED:", type(exc).__name__, exc)
            print("model_list:", app.get_model_list())
        return 0
    except Exception as exc:  # noqa: BLE001
        print("CONNECT FAILED:", type(exc).__name__, exc)
        traceback.print_exc(limit=3)
        return 1


if __name__ == "__main__":
    sys.exit(main())
