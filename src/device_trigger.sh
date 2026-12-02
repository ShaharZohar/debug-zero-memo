#!/bin/sh
# Device-side trigger for Debug Zero Memo
# This script logs a specific string to syslog to alert the remote monitor on the PC.

echo "TRIGGER_MEMO: Manual capture requested from device" logger
echo "Trigger sent. Check your PC monitor."
