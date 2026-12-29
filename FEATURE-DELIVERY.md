# Feature delivery enrollment preparation

Source preparation for [development-planning#68](https://github.com/coreyfloyd/development-planning/issues/68).
This is not an installation or enforcement receipt. No publisher, credential,
required rule, release or provider installation is provisioned by this file.

## Retained source and adoption

The ticket candidate retains `25cadfaa1f58715cd41f3603d8302ebf957cbacb`
and `76218eed8be3b153891450b9bfd20ddbfd0d1229` as ancestors. The former
reconciles the planning publication work; the latter retains the package CI
prerequisite. Neither is evidence of main delivery. Integrate this ticket once
into the existing repository epic branch, then deliver the completed feature
through its one final main PR. Do not replay the retained changes.

[PodcastCrawlerOps#45](https://github.com/coreyfloyd/PodcastCrawlerOps/issues/45)
owns a separate repository's enrollment. Its requirements agree on preserving
existing checks, retaining candidates, controlled invalid/valid proof and
distinguishing preparation from enforcement. It supplies no planning package
publisher or release authority. Reconciliation here does not mark that repository
enrolled or change its branch, CI or adoption records.

Before final delivery, the coordinator must reconcile every still-open feature
candidate and prepared run against current native relations and approved scope.
This source preparation does not assert a complete inventory, rewrite completed
history, reparent abandoned work or authorize deployment.

## Shared check contract

The inspected shared publisher revision is
`9ae1eda5e4ced74480f11edcb9e24ce371f8a434`. It emits a completed check named
`feature-delivery` on the exact PR head. Its public receipt includes repository,
PR number, candidate, target, observation time, authority boundary, opaque scope
and approval digests, policy and publisher digests, check-run ID and actual App ID.
Private approval locations and parent identities stay outside public output.

The shared rule builder requires a positive, observed publisher App ID and a
readable effective-rule response. It prepares a separate main ruleset requiring
`feature-delivery` from that integration ID; it does not replace existing checks.
Do not substitute a guessed ID or install the rule during source preparation.

The current shared CLI accepts a trusted `pull_request_target` event file and
receipt path, and depends on its installed deployment runtime. It is not a
standalone App webhook deployment contract. Do not copy that runtime or private
deployment configuration into this package, execute candidate code with publisher
credentials, or add a speculative workflow to bridge that missing deployment.

Authority is observed at check time. Fresh native and workflow delivery reads
must still validate scope and placement immediately before their own merge.
An external authority edit does not automatically revoke an unchanged-head pass.
Both providers consume the same source-backed publication instructions in
`skills/dev-plan/references/feature-publication.md`.

## External prerequisites and evidence still required

1. The shared runtime owner supplies the delivered policy revision and approved
   public App deployment/event contract, including how trusted events reach the
   installed policy without executing PR code. The App decision is settled;
   this is deployment evidence, not a request to choose another publisher.
2. The account owner completes any separately authorized App creation,
   installation and secret entry. Retain independently observed App identity,
   repository coverage and successful candidate-bound check publication. No
   credential values belong in this repository or its receipts.
3. The coordinator records approved source-backed scope, native child coverage,
   integration branches, repository order and exact candidates using the shared
   contract. Preserve retained candidates and prove any already-delivered piece
   against its actual merged PR rather than replaying it.
4. The enrollment owner captures existing effective main rules and required check
   sources, then performs separately authorized additive enrollment. Record the
   resulting effective `feature-delivery` requirement bound to the verified App,
   with all pre-existing required checks preserved.
5. Using designated disposable candidates, retain an invalid feature refusal and
   valid completed-epic pass, each bound to its actual PR/head/target and publisher
   identity. Verify the ordinary merge route enforces the requirement. Fixture
   tests and this document cannot establish that live result.
6. The release owner follows `RELEASING.md` for the final reviewed candidate:
   exact-candidate SIGN, signed checksums, downloaded-asset verification and
   authorized installs for both providers. Record installed versions and matching
   refusal behavior. No unsigned delivery substitutes for those receipts.

Keep the enrollment ticket active until its epic reaches main and the required
verification passes. Source prepared, installed and enforced are distinct states;
none may be inferred from the previous state.

## Verification and rollback

Keep `.github/workflows/tests.yml` unchanged: the package job runs on main pushes,
main-target PRs and explicit manual execution. Child and epic branch pushes add
no full-suite run. Run `uv run --with pytest python -m pytest -q -s tests` before
committing and `python3 scripts/check-public-range.py origin/main` over the entire
candidate history before pushing. These checks verify package source, not live
enforcement.

Before activation, retain the prior effective rules, required check identities,
installed policy and publisher revisions, both provider versions and the added
rule's identity in the deployment owner's private receipt. A rollback requires
existing authority and a recorded reason; restore that prior enforcement
configuration without deleting branches, native relations or evidence. No
rollback mutation is authorized by this preparation document.
