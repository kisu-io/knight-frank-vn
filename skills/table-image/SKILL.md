# SKILL.md — table-image

**Skill:** table-image  
**Type:** Tool  
**Purpose:** Convert complex data tables to professional dark-theme PNGs

## Usage

```bash
# From JSON file
cat data.json | table-image > output.png

# Inline
table-image --data '{"headers":["A","B"],"rows":[[1,2],[3,4]]}' -o table.png
```

## JSON Format

```json
{
  "title": "Sensitivity Analysis",
  "headers": ["Scenario", "Price", "ROI", "IRR"],
  "rows": [
    ["Bear", "20 tỷ", "30%", "18%"],
    ["Base", "22 tỷ", "44%", "29%"],
    ["Bull", "25 tỷ", "65%", "40%"]
  ]
}
```

## When to Use

- Sensitivity analysis (IRR theo scenarios)
- Cash flow breakdowns
- Complex financial tables
- Data cần visual professional

## Output

Dark-theme PNG with:
- Header row highlighted
- Alternating row colors
- Clean borders
- Centered text

## Tool Location

`~/.openclaw/workspace/tools/table-image.py`
