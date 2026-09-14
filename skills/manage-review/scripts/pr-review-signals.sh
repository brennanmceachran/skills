#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "${script_dir}/common.sh"

pr_number="$(resolve_pr_number "${1:-}")"
repo="$(resolve_repo)"
issue_identifier="$(resolve_issue_identifier 2>/dev/null || true)"
readarray -t repo_parts < <(split_repo "${repo}")
owner="${repo_parts[0]}"
name="${repo_parts[1]}"

reviews="$(gh api "repos/${owner}/${name}/pulls/${pr_number}/reviews")"
review_comments="$(gh api "repos/${owner}/${name}/pulls/${pr_number}/comments")"
reactions="$(gh api "repos/${owner}/${name}/issues/${pr_number}/reactions")"
review_threads="$(
  gh api graphql \
    -f query='query($owner:String!, $name:String!, $number:Int!) {
      repository(owner:$owner, name:$name) {
        pullRequest(number:$number) {
          reviewThreads(first:50) {
            nodes {
              id
              isResolved
              isOutdated
              path
              comments(first:20) {
                nodes {
                  id
                  body
                  createdAt
                  url
                  author { login }
                }
              }
            }
          }
        }
      }
    }' \
    -F owner="${owner}" \
    -F name="${name}" \
    -F number="${pr_number}"
)"

jq -n \
  --arg repo "${repo}" \
  --arg issue_identifier "${issue_identifier}" \
  --argjson pr_number "${pr_number}" \
  --argjson reviews "${reviews}" \
  --argjson review_comments "${review_comments}" \
  --argjson reactions "${reactions}" \
  --argjson review_threads "${review_threads}" '
  ({
    repo: $repo,
    prNumber: $pr_number,
    reviews: $reviews,
    reviewComments: $review_comments,
    reactions: $reactions,
    reviewThreads: $review_threads.data.repository.pullRequest.reviewThreads.nodes
  } + if $issue_identifier == "" then {} else { issueIdentifier: $issue_identifier } end)'
