#!/usr/bin/env bash

set -euo pipefail

resolve_branch() {
  git branch --show-current 2>/dev/null || true
}

resolve_repo() {
  if [[ -n "${GITHUB_REPOSITORY:-}" ]]; then
    printf '%s\n' "${GITHUB_REPOSITORY}"
    return
  fi

  local remote
  remote="$(git remote get-url origin)"

  case "${remote}" in
    git@github.com:*)
      printf '%s\n' "${remote#git@github.com:}" | sed 's/\.git$//'
      ;;
    https://github.com/*)
      printf '%s\n' "${remote#https://github.com/}" | sed 's/\.git$//'
      ;;
    *)
      echo "Unsupported origin remote URL: ${remote}" >&2
      exit 1
      ;;
  esac
}

looks_like_issue_identifier() {
  local value="${1:-}"
  [[ "${value}" =~ ^[A-Za-z][A-Za-z0-9]*-[0-9]+$ ]]
}

resolve_issue_identifier() {
  if [[ $# -gt 0 && -n "${1}" ]]; then
    printf '%s\n' "${1}"
    return
  fi

  local env_name
  for env_name in SYMPHONY_ISSUE_IDENTIFIER ISSUE_IDENTIFIER LINEAR_ISSUE_IDENTIFIER; do
    if [[ -n "${!env_name:-}" ]]; then
      printf '%s\n' "${!env_name}"
      return
    fi
  done

  local workspace_name
  workspace_name="$(basename "$PWD")"
  if looks_like_issue_identifier "${workspace_name}"; then
    printf '%s\n' "${workspace_name}"
    return
  fi

  return 1
}

resolve_pr_number() {
  if [[ $# -gt 0 && -n "${1}" ]]; then
    printf '%s\n' "${1}"
    return
  fi

  local branch
  branch="$(resolve_branch)"
  if [[ -n "${branch}" ]]; then
    local branch_pr
    branch_pr="$(gh pr list --head "${branch}" --state open --json number --jq '.[0].number // empty' 2>/dev/null || true)"
    if [[ -n "${branch_pr}" ]]; then
      printf '%s\n' "${branch_pr}"
      return
    fi
  fi

  gh pr view --json number -q .number
}

split_repo() {
  local repo="${1}"
  printf '%s\n%s\n' "${repo%/*}" "${repo#*/}"
}
