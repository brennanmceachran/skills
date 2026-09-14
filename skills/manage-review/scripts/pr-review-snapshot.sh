#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "${script_dir}/common.sh"

pr_number="$(resolve_pr_number "${1:-}")"
repo="$(resolve_repo)"
issue_identifier="$(resolve_issue_identifier 2>/dev/null || true)"

gh pr view "${pr_number}" --repo "${repo}" --json \
  number,url,title,headRefName,headRefOid,reviewDecision,mergeable,isDraft,statusCheckRollup,updatedAt \
  | jq --arg repo "${repo}" --arg issue_identifier "${issue_identifier}" '
      . + (
        {
          repo: $repo
        } + if $issue_identifier == "" then {} else { issueIdentifier: $issue_identifier } end
      )'
