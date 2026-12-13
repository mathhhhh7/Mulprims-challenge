# Mulprims (Mp) Challenge

Can anyone find the first **10^10^10^24 valid (`UYGUN`)** numbers in **Mulprims**?

## How It Works
A positive input $x$ goes through a 10-step multiplication chain that scales its base-10 logarithm by $10^{10}$:

$$\text{final\_log}_{10} = \log_{10}(x) \times 10^{10}$$

The evaluator checks how close `final_log10` gets to a sequence of target exponents (`HEDEF_USLER`) ranging from $10^{10}$ up to $10^{10^{21}}$ (1 sextillion), using a strict tolerance of **`1e-6`**. If the minimum distance is within `1e-6`, the input is marked **`UYGUN`**; otherwise, **`UYGUN DEGIL`**.

## Rules of the Game
1. **No powers of 10 as exponents:** When entering an exponential expression (`base^exponent` or `base**exponent`), the `exponent` **cannot** be a power of 10 ($1, 10, 100, 1000, \dots$). Trying to use one will trigger a warning and be rejected.
2. **Input modes:** The script supports single-value / exponential testing (`1`), range scanning (`2`), and comma-separated batch testing (`3`).
3. **The challenge:** Even finding a single `UYGUN` match is notoriously elusive—finding the **first 10^10^10^24** is the real test.

## Running the Code
Save the Python script (e.g., `mulprims.py`) and run it:

```bash
python mulprims.py
Found a Match? 

​If you manage to hit UYGUN—or get remarkably close—share your input, the target exponent layer it approached, and how you hunted for it!
(Note: if you discoverd a New formula, or find all 10^10^10^24 numbers. please share!)


(Note 2: ​The tolerance (error margin) is actually 10^{-20} (1e-20), not 10^{-6} (1e-6)).

