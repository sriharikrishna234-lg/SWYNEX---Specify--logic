# Task 1 Report – Specify Logic

**Result:** The 16 supplied practice rows were evaluated against `Y = ~R · E · A · B`; all computed outputs match the supplied `expected_output` values.

**Decision:** Treat reset as active-high and dominant. Output is asserted only when reset is low and enable, input_a, and input_b are all high.

**Clock/reset assumption:** For a synchronous implementation, sample inputs on the rising edge and apply active-high synchronous reset with priority. The dataset has no clock/timing fields, so this is an explicit assumption, not a measured fact.

**Validation:** V01 normal input produces 1. V02 missing `input_b` is rejected without defaulting. V03 `input_a=2` is rejected because inputs must be binary. See `validation-results.csv`.

**Limitations:** Behavioral specification only; no HDL synthesis, physical hardware test, clock frequency, setup/hold, or propagation-delay analysis.
