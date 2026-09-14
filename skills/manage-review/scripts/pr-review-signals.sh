#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./common.sh
source "${script_dir}/common.sh"

pr_number="$(resolve_pr_number "${1:-}")"
repo="$(resolve_repo)"
issue_identifier="$(resolve_issue_identifier 2>/dev/null || true)"
host="$(resolve_host)"
owner="${repo%/*}"
name="${repo#*/}"

reviews="$(gh api --hostname "$host" --paginate --slurp "repos/${owner}/${name}/pulls/${pr_number}/reviews" | jq 'add // []')"
review_comments="$(gh api --hostname "$host" --paginate --slurp "repos/${owner}/${name}/pulls/${pr_number}/comments" | jq 'add // []')"
reactions="$(gh api --hostname "$host" --paginate --slurp "repos/${owner}/${name}/issues/${pr_number}/reactions" | jq 'add // []')"
review_threads="$(
  gh api --hostname "$host" graphql --paginate --slurp \
    -f query='query($owner:String!, $name:String!, $number:Int!, $endCursor:String) {
      repository(owner:$owner, name:$name) {
        pullRequest(number:$number) {
          reviewThreads(first:50, after:$endCursor) {
            pageInfo { hasNextPage endCursor }
            nodes {
              id
              isResolved
              isOutdated
              path
              comments(first:100) {
                pageInfo { hasNextPage endCursor }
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
    reviewThreads: [$review_threads[].data.repository.pullRequest.reviewThreads.nodes[]]
  } + if $issue_identifier == "" then {} else { issueIdentifier: $issue_identifier } end)'
