# cat-shop

Reference assets and planning docs for **Kisumallow** — the Matthew & Zara So cat merchandise brand (Marshy, Luna, Timmie).

**Board:** [Cat online shop](https://simpleoutcome.dev/app/spaces/b5fc2ca4-95e1-4fa4-a672-d065fad2fca7/pods/f13cecb0-edc4-4de5-b531-2bc7a7d307dc) on Simple Outcome.

## Documentation

| Document | Contents |
|----------|----------|
| [docs/business-plan.md](docs/business-plan.md) | Brand, characters, products, legal, operations |
| [docs/progress-summary.md](docs/progress-summary.md) | Timeline of decisions and milestones |
| [docs/open-decisions.md](docs/open-decisions.md) | What needs Matthew's choice next |
| [docs/handover.md](docs/handover.md) | IDs, paths, rules for another bot |

## Reference photos

Approved artwork from the todo board lives under [`photo/`](photo/):

- `photo/models/marshy/`, `luna/`, `timmie/` — character turnaround sheets
- `photo/accessories/` — logo pendant designs
- `photo/themes/christmas/` — Christmas trio art

To refresh from Simple Outcome (requires `SIMPLEOUTCOME_API_KEY`):

```powershell
python scripts/sync_pod_photos.py
```

## Scripts

- [`scripts/sync_pod_photos.py`](scripts/sync_pod_photos.py) — MCP download of all `soimg` images from the cat-shop pod into `photo/`.