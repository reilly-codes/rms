#!/bin/sh
# notify.sh "message" - tells the owner a job is done. Tries every method, never fails.
MSG="${1:-done}"
printf '\a'
command -v notify-send >/dev/null 2>&1 && notify-send "RMS agent" "$MSG"
command -v osascript >/dev/null 2>&1 && osascript -e "display notification \"$MSG\" with title \"RMS agent\""
if [ -n "$NTFY_TOPIC" ] && command -v curl >/dev/null 2>&1; then
  curl -s -d "$MSG" "https://ntfy.sh/$NTFY_TOPIC" >/dev/null
fi
echo "NOTIFY: $MSG"
exit 0
