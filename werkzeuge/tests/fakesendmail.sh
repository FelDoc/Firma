#!/bin/sh
{ echo "=== MAIL $(date +%T) args: $*"; cat; echo; } >> "$(dirname "$0")/mails.log"
