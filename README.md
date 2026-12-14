# SWYNEX – Specify Logic (Task 1)

## Project purpose
A simulated digital-controller logic specification based on the supplied fictional practice dataset. This is not a real client or production design.

## Supplied inputs
- `practice-data-original.csv` — original 16-row practice input.
- `data-dictionary-original.csv` — supplied field definitions.
- `validation-template-original.csv` — original three-row validation template.

The dictionary identifies `case_id` as a text identifier and the other fields as fictional practice values. No physical units or timing values are specified.

## Logic specification
For binary inputs:

`output = NOT(reset) AND enable AND input_a AND input_b`

Equivalent Boolean expression: `Y = ~R · E · A · B`.

Reset is treated as active-high and dominant: when `reset=1`, output is 0 regardless of other inputs. When reset is inactive (`reset=0`), output is 1 only if enable, input_a and input_b are all 1.

## Truth table
See `truth-table.csv`. It contains the 16 combinations present in the supplied dataset.

## Clock/reset assumptions
- The task asks for clock/reset assumptions but the supplied CSVs contain no clock signal, clock frequency, timing, or reset-release timing data.
- For a synchronous implementation assumption, inputs and reset are sampled on the active rising edge of an external clock; the output register updates on that edge.
- Reset is assumed active-high and synchronous to that clock, with priority over enable and data inputs.
- No clock frequency, setup/hold times, propagation delays, metastability behavior, or reset recovery/removal constraints are specified. These require a hardware-level design brief and are not inferred from the practice data.
- The supplied rows only establish the observed reset truth behavior (reset=1 -> expected_output=0); synchronous timing is a documented design assumption, not something proven by the CSV.

## Data handling and assumptions
- `case_id` is preserved as text.
- `reset`, `enable`, `input_a`, `input_b`, and `expected_output` are treated as binary values 0 or 1, as shown by the supplied practice records.
- No missing values are silently replaced.
- Missing required inputs and values outside {0,1} are rejected.
- Two extra validation inputs are clearly labeled synthetic in the validation results.

## Workflow (original to output)
1. Read the original practice CSV and data dictionary.
2. Preserve originals unchanged in this folder.
3. Apply the Boolean rule and strict input checks.
4. Write `working-output.csv` with observed output and expected-value comparison.
5. Record normal, missing-input, and constraint-violation checks in `validation-results.csv` and `completed-validation-template.csv`.

## Validation
- All 16 supplied practice records were recomputed and compared with `expected_output`; see `working-output.csv`.
- Three separate validation cases are recorded in `validation-results.csv`.
- `PASS` means the observed behavior met the documented expectation, including deliberate rejection of invalid inputs. It does not mean invalid data was accepted.

## Files
- `truth-table.csv` — required truth table.
- `working-output.csv` — practice input plus computed output and comparison.
- `validation-results.csv` — three validation cases with expected, observed, and evidence.
- `completed-validation-template.csv` — completed version of the supplied template.
- `validate_controller.py` — reproducible local validation script.
- `*_original.csv` — unchanged source CSVs.

## Reproduce
Use Python 3 with pandas installed. From this folder run:

`python validate_controller.py`

The script checks all 16 supplied records and the normal, missing, and out-of-range input behaviors.

## Limitations
This is a behavioral logic specification only. It is not synthesized, simulated in an HDL, timed, or verified on physical hardware. The synchronous clock assumption is not established by the provided data. The task brief does not supply a clock period or detailed electrical/timing constraints.
