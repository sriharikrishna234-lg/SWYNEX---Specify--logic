import pandas as pd

def controller_output(reset, enable, input_a, input_b):
    values = [reset, enable, input_a, input_b]
    if any(pd.isna(v) for v in values):
        raise ValueError("Missing input: reset, enable, input_a and input_b are required.")
    if any(v not in (0, 1) for v in values):
        raise ValueError("Constraint violation: digital inputs must be 0 or 1.")
    # Active-high reset has priority; output is asserted only when reset=0
    # and enable=input_a=input_b=1.
    return int(reset == 0 and enable == 1 and input_a == 1 and input_b == 1)

data = pd.read_csv("practice-data-original.csv", dtype={"case_id": str})
data["observed_output"] = data.apply(
    lambda r: controller_output(r["reset"], r["enable"], r["input_a"], r["input_b"]),
    axis=1
)
data["match_expected"] = data["observed_output"] == data["expected_output"]
data.to_csv("working-output-reproduced.csv", index=False)

assert data["match_expected"].all(), "One or more supplied practice rows did not match."
assert controller_output(0, 1, 1, 1) == 1
for args in [(0, 1, 1, None), (0, 1, 2, 1)]:
    try:
        controller_output(*args)
    except (ValueError, TypeError):
        pass
    else:
        raise AssertionError(f"Invalid input was not rejected: {args}")

print(f"PASS: {len(data)} supplied practice rows match expected_output.")
print("PASS: normal, missing-input, and out-of-range validation cases.")
