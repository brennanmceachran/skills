#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() {
  cat >&2 <<'EOF'
Usage:
  pr-current-cycle-signals.sh <since> [pr_number] [head_sha] [reviewer_login]

Examples:
  pr-current-cycle-signals.sh 2026-03-19T17:00:00Z
  pr-current-cycle-signals.sh 2026-03-19T17:00:00Z 82
  pr-current-cycle-signals.sh 2026-03-19T17:00:00Z 82 2c2face chatgpt-codex-connector[bot]
EOF
  exit 1
}

if [[ $# -lt 1 ]]; then
  usage
fi

since="${1}"
pr_number="${2:-}"
head_sha="${3:-}"
reviewer_login="${4:-chatgpt-codex-connector[bot]}"

if [[ -z "${pr_number}" ]]; then
  pr_number="$("${script_dir}/pr-review-snapshot.sh" | jq -r '.number')"
fi

signals="$("${script_dir}/pr-review-signals.sh" "${pr_number}")"

if [[ -z "${head_sha}" ]]; then
  head_sha="$("${script_dir}/pr-review-snapshot.sh" "${pr_number}" | jq -r '.headRefOid')"
fi

printf '%s\n' "${signals}" | jq \
  --arg head "${head_sha}" \
  --arg since "${since}" \
  --arg reviewer "${reviewer_login}" '
  . + {
    currentCycle: {
      reviewer: $reviewer,
      headSha: $head,
      since: $since,
      reviews: [
        .reviews[]
        | select(
            .user.login == $reviewer
            and (
              .commit_id == $head
              or .submitted_at >= $since
            )
          )
      ],
      reviewComments: [
        .reviewComments[]
        | select(
            .user.login == $reviewer
            and (
              .commit_id == $head
              or .created_at >= $since
            )
          )
      ],
      reactions: [
        .reactions[]
        | select(
            .user.login == $reviewer
            and .created_at >= $since
          )
      ]
    }
  }'
