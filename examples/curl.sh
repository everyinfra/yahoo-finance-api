#!/usr/bin/env bash
# Yahoo Finance API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Yahoo Finance API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search AAPL
#   bash examples/curl.sh history AAPL
#   bash examples/curl.sh financials AAPL
#   bash examples/curl.sh news AAPL
#   bash examples/curl.sh analyst AAPL
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|history|financials|news|analyst> <value>"}
value=${2:?"value: a ticker such as AAPL"}

case "$action" in
  search | history | financials | news | analyst) params="{\"keyword\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, history, financials, news or analyst)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"yahoo_finance\",\"action\":\"$action\",\"params\":$params}"
echo
