"""Map project behavior to suites as it is introduced. Unmapped inputs widen to the full gate."""

FULL = (
    "src/hsn_kit/quality/task_",
    "src/hsn_kit/quality/project_",
    "src/hsn_kit/quality/full_suite.py",
    "src/hsn_kit/db/",
    "src/hsn_kit/contracts/",
    "contracts/",
)
UNITS = {
    "src/hsn_kit/quality/": "tests/quality",
    "src/hsn_kit/metadata.py": "tests/test_metadata.py",
    "src/hsn_kit/cli.py": "tests/test_cli.py",
}
# Most specific prefix under src/hsn_kit/ first. For example, map "orders/" to
# ("tests/integration/test_orders.py::test_retry",). Its units live in tests/orders.
BOUNDARIES: dict[str, tuple[str, ...]] = {}
# Add the synthetic recovery history with the first service boundary.
GROUP_CASES: tuple[str, ...] = ()
# Projects with live adapters or heavy checks name required node IDs here.
LIVE_CASES: tuple[str, ...] = ()
RELEASE_CASES: tuple[str, ...] = ()

# Map each disposable adapter target to its compatibility, login and write paths.
LOCAL_ADAPTERS: dict[str, tuple[str, ...]] = {}
