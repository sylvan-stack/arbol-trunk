"""Optional Arbol instructions selected in the local flag profile (STE-0.37)."""

import json
import re
from pathlib import Path

from installation_paths import installation_root

GROUP = "agent_policy__system_instructions"
GIT_IDENTITY_GROUP = "agent_policy__git_identity"
INSTRUCTIONS = {
    f"{GROUP}__require_validation_summary": (
        "When you change code, summarize the checks you ran, their outcomes, "
        "and any relevant checks still pending in your final response."
    ),
    f"{GROUP}__state_assumptions": (
        "When you proceed on a consequential assumption, state it in your final response "
        "so the user can verify it."
    ),
    f"{GROUP}__require_dependency_approval": (
        "Get the user's approval before adding a new runtime dependency. If approval is still "
        "needed, name the dependency, explain why it is needed, and wait for approval before adding it."
    ),
    f"{GROUP}__limit_edit_scope": (
        "Keep edits within the requested scope. Leave unrelated cleanup, refactoring, and "
        "formatting for separate work."
    ),
    f"{GROUP}__require_fix_evidence": (
        "Before declaring a bug fixed, give evidence from its normal entry point. If verification "
        "is unavailable or outside the authorized scope, identify what remains unverified."
    ),
    f"{GROUP}__cite_sources_for_findings": (
        "In research and reviews, cite the file and line or document section that supports each "
        "substantive finding."
    ),
    f"{GROUP}__require_migration_rollback": (
        "Before applying a schema or data migration, describe how to restore the previous schema "
        "and affected data if the migration fails. Identify anything that cannot be recovered."
    ),
}
WORKFLOW_INSTRUCTIONS = {
    f"{GROUP}__require_specified_behavior": (
        "When planning a Saga, Arc, Beat, or implementation step, check that the specification "
        "covers the requested behavior. Pause planning that behavior where the specification "
        "has a gap. Ask the owner to resolve it and record the decision in the specification before resuming."
    ),
    f"{GROUP}__check_owner_goal_conflicts": (
        "If proposed work conflicts with an active Owner Goal, cite its ID and ask the owner "
        "to resolve the conflict before proceeding with the affected work."
    ),
    f"{GROUP}__limit_delivery_scope": (
        "Keep delivery Sagas, Arcs, and Beats within the agreed implementation and the work "
        "needed to produce its deliverable, including the Build."
    ),
    f"{GROUP}__separate_extra_work": (
        "Propose extra testing, review, or qualification as a separate Saga at the lowest priority. "
        "Keep it out of delivery orders and dependencies so delivery can proceed."
    ),
    f"{GROUP}__require_delegation_request": (
        "Start parallel agent work only when the owner requested it or an applicable instruction authorizes delegation."
    ),
    f"{GROUP}__require_reported_test_bug": "Retain a regression test only for a specific bug the owner found and reported.",
    f"{GROUP}__limit_unit_diagnostics": (
        "When using unit tests to diagnose an implementation issue, keep them focused on that issue "
        "and discard temporary test source after diagnosis."
    ),
    f"{GROUP}__exclude_integration_and_mocks": "Keep integration tests and mocks outside implementation Beats.",
    f"{GROUP}__require_verification_scope": (
        "Ask the owner for explicit scope before running behavioral verification outside the promotion unit selection."
    ),
    f"{GROUP}__require_mid_tier_scope": (
        "Run mid-tier tests only when the owner explicitly requests that tier, even if other verification is in scope."
    ),
    f"{GROUP}__require_rerun_approval": (
        "Get fresh approval before repeating a test run when the component requires per-run consent."
    ),
    f"{GROUP}__require_applicable_runbooks": (
        "Consult and follow the applicable local skill or runbook before using the workflow or tool it covers. "
        "Read the operation guide or tool manual that the skill names."
    ),
    f"{GROUP}__require_prescribed_tool": (
        "Use the tool prescribed by the project or workflow. For Cloudflare, use the cf CLI unless the project "
        "has a Wrangler configuration file. Keep Wrangler for development, builds, and deployment in that project."
    ),
    f"{GROUP}__require_workflow_opt_in": (
        "Start opt-in workflows only when the owner explicitly activates them. "
        "For Nex Colab, (use colab), /use-colab, and $use-colab select map use for the current work. "
        "/colab or $colab starts an exchange or showup. "
        "/learn or $learn starts learn mode for the whole session until the owner ends it."
    ),
    f"{GROUP}__require_corpus_placement": (
        "Resolve the repository's artifact root before writing authored documents. "
        "Place them in that corpus and follow the destination's authoring conventions."
    ),
    f"{GROUP}__exclude_runtime_output": (
        "Keep temporary output, packages, caches, and raw runtime evidence outside the authored corpus. "
        "Record the relevant location and source revision in authored reports."
    ),
    f"{GROUP}__require_valid_source_refs": (
        "Use supported, root-qualified Source Refs for authored claims that depend on a source. "
        "Verify that each ref resolves to the supporting file, section, or symbol in an enabled repository."
    ),
    f"{GROUP}__require_ingest_approval": (
        "Get the owner's authorization for the repository and scope of a Mycel ingest before running it."
    ),
    f"{GROUP}__require_embedding_approval": (
        "Get the owner's authorization for the Mycel embedding pass and its scope separately from ingest approval. "
        "This applies when embedding is requested through ingest as well."
    ),
    f"{GROUP}__require_pin_evidence": (
        "Review actual conformance and record evidence for the source and dependant revisions before "
        "changing a provenance pin or confirming a claim."
    ),
    f"{GROUP}__split_long_jobs": (
        "Split work that may run past five minutes into the smallest practical steps the tool supports. "
        "Run the steps in order."
    ),
    f"{GROUP}__record_long_job_owner": (
        "Record commands that may run past five minutes with bgjob, including indivisible commands. "
        "Use the owning Beat ID or the Outside Sagas prefix in the job name. "
        "Use bgjob watch if a command already running turns out to be long."
    ),
    f"{GROUP}__limit_jobs_to_one_repo": (
        "Scope each Mycel ingest or embedding invocation to one repository with --repo <name>, "
        "regardless of the command's duration."
    ),
    f"{GROUP}__sync_design_system": (
        "When a change affects observable Arbol UI or UX, update the maintained arbol-design-system reference "
        "in the same task and follow its synchronization workflow."
    ),
    f"{GROUP}__check_publication_privacy": (
        "Before a push or other publication the owner authorized, check what it would publish for credentials, "
        "real account data, other people, employer or client context, and server access details. "
        "Keep private work material out of public corpora."
    ),
    f"{GROUP}__redact_production_logs": (
        "When a report includes production log evidence, redact guest names, phone numbers, email addresses, "
        "comments and other personal details. Include only the records the diagnosis needs."
    ),
    f"{GROUP}__queue_pr_findings": (
        "When reviewing a pull request, keep verified findings and their drafted comments in the review queue "
        "for the human reviewer, who decides what is posted."
    ),
    f"{GROUP}__pause_at_application_review": (
        "When preparing a job application, stop at the final review screen and leave the draft "
        "for the owner to review and submit."
    ),
}
GIT_IDENTITY_INSTRUCTIONS = {
    f"{GIT_IDENTITY_GROUP}__require_owner_identity": (
        "Use the configured Git identity for the author and committer. If Git has no identity, ask the owner before committing."
    ),
    f"{GIT_IDENTITY_GROUP}__disallow_commit_attribution": (
        "Keep agent or tool credit out of commit messages and trailers, including co-authorship and generated-by lines."
    ),
    f"{GIT_IDENTITY_GROUP}__disallow_pr_attribution": (
        "Keep agent or tool credit and session links out of pull request titles and descriptions."
    ),
    f"{GIT_IDENTITY_GROUP}__require_history_rewrite_request": (
        "Rewrite existing commit history to change an identity or attribution only when the owner requests that change."
    ),
}
FLAG_KEY = re.compile(r"[a-z][a-zA-Z0-9_-]{0,63}")
FORESTER_GROUP_OVERRIDE = "agent_policy__forester__group_override"
RUN_FORESTER = "agent_policy__forester__run"


def flag_profile(home: Path) -> dict[str, dict[str, object]]:
    """The entries of the local flag profile, or none when it is missing or malformed."""
    path = installation_root(home) / "appconfig" / "Arbol:Local:Features.json"
    try:
        profile = json.loads(path.read_bytes())
    except (OSError, ValueError, RecursionError):
        return {}
    if not isinstance(profile, dict) or any(
        not FLAG_KEY.fullmatch(key)
        or not isinstance(entry, dict)
        or type(entry.get("enabled")) is not bool
        for key, entry in profile.items()
    ):
        return {}
    return profile


def checked_at_action(profile: dict[str, dict[str, object]]) -> set[str]:
    """The Git identity rules set to Check, which Forester checks at the action (FOR-2.13).

    Check is a saved individual state, so a group override leaves none. With Run Forester
    Off nothing is checked and the rule is sent as in On.
    """
    forester = profile.get(FORESTER_GROUP_OVERRIDE) or profile.get(RUN_FORESTER) or {"enabled": True}
    if f"{GIT_IDENTITY_GROUP}__group_override" in profile or not forester["enabled"]:
        return set()
    return {
        key
        for key in GIT_IDENTITY_INSTRUCTIONS
        if key in profile and profile[key]["enabled"] and profile[key].get("delivery") == "on_violation"
    }


def assemble(home: Path, glossary: str | None = None) -> str | None:
    profile = flag_profile(home)
    flags = {key: entry["enabled"] for key, entry in profile.items()}
    checked = checked_at_action(profile)
    # Workflow and Git guidance applied before these switches were introduced.
    enabled = [
        instruction
        for group, fallback, instructions in (
            (GROUP, False, INSTRUCTIONS),
            (GROUP, True, WORKFLOW_INSTRUCTIONS),
            (GIT_IDENTITY_GROUP, True, GIT_IDENTITY_INSTRUCTIONS),
        )
        for key, instruction in instructions.items()
        if key not in checked and flags.get(f"{group}__group_override", flags.get(key, fallback))
    ]
    instructions = "\n\n".join(["## System Instructions", *enabled]) if enabled else None
    return with_glossary(instructions, glossary)


def with_glossary(instructions: str | None, glossary: str | None) -> str | None:
    if instructions and glossary:
        return f"{instructions}\n\n{glossary}"
    return instructions or glossary
