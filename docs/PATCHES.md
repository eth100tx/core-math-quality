# Using a CORE-MATH patch

The workbench offers its original contributions, including original patch
changes and regression inputs, under the [MIT license](../LICENSE).
You can apply, adapt and redistribute those contributions under those terms.
Include the copyright and permission notices with copies or substantial
portions. Existing upstream material keeps its own terms and notices.
Check the exact target files, including any third-party content.

**Git skips the preamble.** When incorporating code, keep the applicable
notice in the distributed sources or accompanying notices. Preserve the
upstream headers. See the [December 14 examples](../candidates/2026-12-14-licensed/README.md).

## Review and apply

Read the patch header for the upstream base, scope, notice, test evidence,
limitations and adoption status. Compare the **whole file** SHA-256 against
the published manifest. The checksum inside the patch covers the diff only.
In a clean disposable checkout of the intended upstream project, set
`PATCH` to the absolute patch path and `BASE` to the full base commit.

```sh
test "$(git rev-parse HEAD)" = "$BASE" &&
test -z "$(git status --porcelain)" &&
git apply --check "$PATCH" &&
git apply "$PATCH" &&
git diff --check
```

Review the resulting changes and replay the linked tests under the
applicable limits. Check for intervening upstream work before adoption.
A clean application establishes only that the diff fits that tree.

## Prepare a candidate

1. Check the license, author notices and origin of each affected file and
   contribution. Resolve unclear rights before sharing. Never assign a license
   to third-party material on someone else's behalf. Use this packager only
   for original workbench contributions covered by the root MIT license.
2. Test the exact raw diff in a disposable copy. Record the full base,
   reproducer, before/after results, toolchain, limits, controls and independent
   review. Use the [candidate template](../templates/PATCH.md). Include the
   applicable notice in the applied files or a distribution notice where
   appropriate. Check adoption at a separately recorded current upstream pin.
3. Link a reviewed evidence commit that identifies the raw diff by SHA-256.
   If necessary publish the sanitized review and its digest first, with the
   package marked pending. Keep the raw file under ignored `.work/`.
   From the workbench root, use a fresh output path and real metadata.

```sh
python3 tools/patch_notice.py .work/change.diff "$OUTPUT" \
  --base "$BASE" --scope "$PROBLEM" --upstream "$PROJECT_FILES_AND_NOTICES" \
  --tested "$TESTS_AND_REPLAY" --limits "$LIMITS" --status "$ADOPTION" \
  --evidence "$PINNED_WORKBENCH_URL"
```

4. Check the packaged file with Git on the exact base and on the intended
   current target. Apply both raw and packaged versions to separate clean
   copies of the base and compare every changed file byte for byte.
   Re-test changed hunks. If the target diverged, refresh and test the diff
   or label it historical. Never recommend applying a superseded patch.
5. Publish the package digest, copyable commands, test results, review scope
   and outstanding limits. Run `python3 validate.py` and inspect the staged
   diff. The validator checks format, notice and embedded digest. It cannot
   establish rights, actual test execution or upstream acceptance.
   [Legacy exceptions](../config/legacy-patches.json) freeze the paths and
   exact bytes of patches predating this rule at `41ac27db`. Do not add
   exceptions for new work or send an old bare diff as a new candidate.
6. Verify remote bytes. When authorized to send, attach only the checked
   package or link its immutable revision. State the license for original
   changes and inputs, preserve upstream notices, and identify the base,
   evidence and next action. Verify recipient and delivered bytes separately.
