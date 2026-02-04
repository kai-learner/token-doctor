#!/bin/bash
# token-doctor report
# Track token usage and savings over time

WORKSPACE="${1:-.}"
STATE_FILE="$WORKSPACE/.token-doctor-metrics.json"

# Initialize if needed
if [ ! -f "$STATE_FILE" ]; then
  cat > "$STATE_FILE" << 'EOF'
{
  "baseline": null,
  "optimized": null,
  "history": []
}
EOF
fi

# Read current state
STATE=$(cat "$STATE_FILE")

echo "=== Token Doctor Report ==="
echo ""
echo "To see detailed token usage:"
echo "  Run /status (shows current session)"
echo "  Run /context list (shows context breakdown)"
echo ""
echo "Manual tracking:"
echo "1. Note input/output tokens from /status before optimizations"
echo "2. Apply optimizations"
echo "3. Run same operations"
echo "4. Compare metrics"
echo ""
echo "Example metric tracking:"
echo "  Baseline (before): 30,000 input tokens"
echo "  Optimized (after): 15,000 input tokens"
echo "  Reduction: 50%"
echo ""
echo "To save metrics manually:"
echo "  echo '{\"date\": \"2026-02-04\", \"input\": 30000, \"output\": 5000}' >> session-metrics.json"
echo ""
