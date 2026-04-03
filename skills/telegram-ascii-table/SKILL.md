# SKILL.md — telegram-ascii-table

**Skill:** telegram-ascii-table  
**Type:** Tool  
**Purpose:** Create formatted ASCII tables optimized for Telegram

## Usage

```bash
# Standard table
echo '{"headers":["Metric","Value"],"rows":[["IRR","44%"],["ROI","90%"]]}' | telegram-ascii-table

# Mobile-optimized (compact)
echo '{"headers":["Metric","Value"],"rows":...}' | telegram-ascii-table --mobile

# Key-value format
echo '{"title":"Risk Assessment","data":{"Liquidity":"High","Yield":"Medium"}}' | telegram-ascii-table --mobile
```

## JSON Formats

### Standard Table
```json
{
  "title": "Key Metrics",
  "headers": ["Metric", "Value", "Benchmark"],
  "rows": [
    ["IRR", "44%", "12%"],
    ["Cap Rate", "5.2%", "6%"]
  ]
}
```

### Key-Value (for simple data)
```json
{
  "title": "Quick Assessment",
  "data": {
    "IRR": "44%",
    "LTV": "65%",
    "Status": "GO"
  }
}
```

## When to Use

- Risk assessments (3-5 items)
- Quick metrics summary
- Key-value data
- Simple comparisons

## Flags

| Flag | Effect |
|------|--------|
| `--mobile` | Compact format, fits mobile screens |

## Output Format

ASCII table using box-drawing characters. Renders well in Telegram monospace.

## Tool Location

`~/.openclaw/workspace/tools/telegram-ascii-table.py`
