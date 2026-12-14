# Reproduce the December 13 checks

Use the implementation revision in [INVENTORY.json](INVENTORY.json). Verify [source hashes](sources.json) before copying the four pow files into an empty ignored work directory. Keep tan.c unchanged. Use Python 3.10+ with assertions enabled. Under the operator's one-runner coordination and outer time limit, set Q to the workbench root, D to this dated directory, W to that disposable work directory and TAN to the pinned tan.c.

```sh
timeout 90 python3 -B "$D/tan_words.py" "$TAN"
timeout 90 python3 -B "$D/tan_tail.py" "$TAN"
```

Compare with [tan.json](tan.json) and [tail.json](tail.json). Apply the patch only on a disposable copy with `git apply --check` followed by `git apply` at the implementation root. The scripts require the unpatched source hash.

For the native replay use Linux x86-64 with v3 support, GCC 13.3, clang-18 (18.1.3), MPFR 4.2.1 and GMP 6.3.0. The standard doctor covers the two GCC profiles and Clang baseline. Clang v3 is a supplemental build on that same host. Run the three doctors before taking the additional replay lock. The doctors take the lock themselves.

```sh
set -eu
cd "$W"
for profile in gcc-linux-x86_64 gcc-linux-x86_64-v3 clang-linux-x86_64
do
  timeout 90 python3 "$Q/quality.py" doctor --profile "$profile"
done
cp "$D/probe.c" .
cert="$Q/candidates/pow-three-halves/certificates.json"
timeout 30 python3 -I -B "$Q/candidates/pow-three-halves/check_certificate.py" "$cert"
python3 - "$cert" > cert.txt <<'PY'
import json, sys
for row in json.load(open(sys.argv[1]))['rows']:
    print(row['x'], '3ff8000000000000 cert')
PY
old="$Q/weekly/2026-11-30-followup"
cat "$old/pow-input.txt" "$old/pow-derived-input.txt" cert.txt > all.txt
timeout 780 bash "$D/replay.sh"
timeout 60 python3 "$D/verify_pow.py" "$Q" "$W" > checked.json
```

Compare parsed checked.json with [pow.json](pow.json). The CSV hashes include flags and errno and may vary on other systems. The verifier checks input order, modes, oracle results and both intentional faults. The direct 53-bit target reference used here is archived in the November 30 directory. The new probe brackets values using 1024-bit MPFR and requires the same binary64 rounding at both endpoints, with explicit positive extreme handling. The old references and the new brackets share MPFR. The 644 certificates additionally use exact integer arithmetic. No full-corpus claim is made.

The final verifier is mandatory. An exit code of one from the native probe preserves discrepancies for analysis. The tangent receipt labels for 1,022 exponents and zero wrap candidates reflect the fixed loop range and assertions in the checkers.
