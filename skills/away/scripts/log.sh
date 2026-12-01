#!/usr/bin/env bash
# Append one row to an away-run decision log (TSV).
# Usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>
# Adapted from pstack's show-me-your-work (MIT, Lauren Tan).
set -euo pipefail

if [ "$#" -ne 6 ]; then
	printf 'usage: log.sh <logfile> <phase> <decision> <why> <evidence> <result>\n' >&2
	exit 1
fi

logfile="$1"
shift

mkdir -p "$(dirname "$logfile")"

# Append the header with >>, never >, so a failed size test cannot wipe rows.
if [ ! -s "$logfile" ]; then
	printf 'ts\tphase\tdecision\twhy\tevidence\tresult\n' >> "$logfile"
fi

# One line per cell; a leading = + - @ is quoted so spreadsheets do not run it as a formula.
clean() {
	local v
	v=$(printf '%s' "$1" | tr '\t\n\r' '   ')
	case "$v" in
		=*|+*|-*|@*) printf "'%s" "$v" ;;
		*) printf '%s' "$v" ;;
	esac
}

printf '%s\t%s\t%s\t%s\t%s\t%s\n' \
	"$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
	"$(clean "$1")" "$(clean "$2")" "$(clean "$3")" "$(clean "$4")" "$(clean "$5")" \
	>> "$logfile"
