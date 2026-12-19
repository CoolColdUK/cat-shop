# Kisumallow — Conversation & Progress Summary

*Updated: 19 December 2026*

## Nov 2026 — Strategy & Naming

Agreed on Etsy → Shopify + TikTok/Instagram content led by Zara; narrowed brand name to **Kisumallow** (dropped Marshy Club, Marshy Mallow, Marshie).

## 6–13 Dec 2026 — Suppliers, Christmas & K-pop Art

- Researched UK DTF suppliers (`dtftransfer.co.uk` and Direct DTF).
- Created Christmas trio artwork (gift box, empty stockings, sleigh — all on the Christmas board card) and explored 10 Christmas concepts.
- Developed K-pop music trio artwork (removed Timmie's bucket hat, gave Marshy and Luna open smiles, refined logo charm). Paused K-pop v6 smudge cleanup and 7-point sun spacing to save quota.

## 15 Dec 2026 — Pendants & Turnaround Sheets

- Approved **Pendant 1** (traced logo with hanging star) and created **Pendant 2** (redrawn ring + matching dangling star), uploaded to *Brand logo pendant designs*.
- Removed pendants from Marshy, Luna, and Timmie turnaround sheets (keeping plain collars) and updated all three character cards.

## 15–16 Dec 2026 — Local ComfyUI Setup

- Switched local image generation to ComfyUI at `http://127.0.0.1:8188`.
- Built `C:\Users\heat_\grokbot\scripts\generate.ps1`, verified with two Marshy test generations (both uploaded to the Marshy card), and removed the extra `C:\AI\grokbot` link.

## 19 Dec 2026 — Skill, Auto-Start, Christmas Trio Batch & Reference Repo

- Created the shared `generate-images-locally` skill across all bots.
- Updated `generate.ps1` with a one-shot ComfyUI auto-start check (though auto-start did not work cleanly in practice, so ComfyUI was started separately).
- Generated 3 Christmas trio options (896×672, 4 steps, seeds `1674612711`, `966030393`, `681826091`) from the combined Marshy/Luna/Timmie reference and delivered them straight to chat for review.
- Published **[cat-shop](https://github.com/CoolColdUK/cat-shop)** with board reference photos under `photo/` (synced from Simple Outcome pod images via MCP).