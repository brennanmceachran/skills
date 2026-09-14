#!/usr/bin/env bash
set -euo pipefail

resolve_repo() {
  gh repo view --json nameWithOwner --jq .nameWithOwner
}

resolve_host() {
  local url
  url="$(gh repo view --json url --jq .url)"
  url="${url#https://}"
  printf '%s\n' "${url%%/*}"
}

resolve_issue_identifier() {
  local env_name
  for env_name in ISSUE_IDENTIFIER LINEAR_ISSUE_IDENTIFIER; do
    if [[ -n "${!env_name:-}" ]]; then
      printf '%s\n' "${!env_name}"
      return
    fi
  done
  return 1
}

resolve_pr_number() {
  if [[ -n "${1:-}" ]]; then
    printf '%s\n' "$1"
  else
    gh pr view --json number --jq .number
  fi
}
