# Kisumallow — Business Plan

*Updated: 19 December 2026*

## Brand & Ownership

- **Brand:** **Kisumallow** (*kisu* = Finnish for kitty + *mallow* for Marshmallow)
- **Owners:** Matthew So (Southampton, UK — operations, shop owner) and daughter **Zara So** (partner, content lead & storyteller)
- **Goal:** Build a consistent **£500–£3,000/month** cat merchandise brand, starting with launch and first steady sales before scaling.
- **Channel strategy:**
  - **Storefront:** Start on **Etsy** (Matthew already sells t-shirts on Etsy, mostly to US customers), then expand to **Shopify** once traction is proven.
  - **Marketing:** Daily TikTok and Instagram cat content led by Zara, built around the three cats' world.

## Character Bible & Artwork Rules

- **Marshy** *(Matthew's real ragdoll)*: Cream and taupe ragdoll, blue eyes, pink collar, joyful open-mouthed smile.
- **Luna** *(best friend's cat)*: Black cat, purple eyes, lavender collar, joyful open-mouthed smile. In product art she **always wears her green scarf**, tied low with the charm showing.
- **Timmie** *(best friend's cat)*: Orange tabby, green eyes, mint collar.
- **Brand logo charm:** Sun with cat ears on its top two points, crescent moon, and star.
  - **Turnaround sheets:** Plain collars (no pendants).
  - **Product art:** Logo charm shown where worn.
- **Hard creative rules:**
  - Artwork only — no product mockups unless requested.
  - Every cat must have **exactly 4 legs/paws**.
  - **No gingerbread** anywhere.
  - Any **Christmas stockings must be empty**.
  - **No text, band names, or slogans** on K-pop/music art.

## Product & Production Strategy

- **Core range:** Stickers, mugs, totes, hoodies, t-shirts, notebooks, and similar merch featuring the chibi cat trio.
- **Fulfilment:**
  - **US POD** for US Etsy buyers (tracked on board card `US POD`).
  - **UK DTF Transfers** for local/UK prints (quotes verified 6 Dec 2026, incl. VAT):
    - **Primary pick:** `dtftransfer.co.uk` — £13/m (£11/m at 2–5m), Trustpilot 4.9 (151 reviews), sample box £2.
    - **Cheaper alternative:** Direct DTF — £9.50/m, free sample pack + £3 postage.
    - **Next step:** Order both sample packs (~£5 total) once approved.

## Legal & Compliance

- **Cost-conscious approach:** Defer UK trademark registration and paid legal work until monthly revenue reaches **~£300–£500/month**.
- **Cat likeness rights:** Written permission from Matthew's best friend is still needed for commercial use of Luna and Timmie.
- **UK compliance scope:** Sole trader registration, UK consumer law, and product safety/labelling as sales scale.
- **Approval rule:** Never register, buy, sign up, spend money, or contact anyone without Matthew's explicit go-ahead.

## Operations & Asset Tracking

- **Project board:** Simple Outcome **Cat online shop** todo board (pod `f13cecb0-edc4-4de5-b531-2bc7a7d307dc`), with columns *This week*, *Next*, *Later*, *Done*, and *Artwork*.
- **Asset rule:** Kisumallow artwork assets go on the matching board card as a new comment with the image (after Matthew picks the image he wants to keep).
- **Git reference photos:** This repo's [`photo/`](../photo/) tree mirrors approved board images (models, accessories, themes).
- **Local AI image pipeline (laptop `predator`, RTX 3060 6GB):**
  - **Engine:** Local **ComfyUI v0.48.0** (`http://127.0.0.1:8188`, Stability Matrix at `C:\ai\StabilityMatrix\Data\Packages\ComfyUI`) running **FLUX.2 Klein 4B GGUF** (`flux-2-klein-4b-Q4_K_M.gguf`, `Qwen3-4B-Q4_K_M.gguf`, `flux2-vae.safetensors`, 4 steps, `euler`, `cfg 1`).
  - **Folder & script:** Single bot folder `C:\Users\heat_\grokbot\` (`scripts\generate.ps1`, `refs\`, `images\`).
  - **Approval & token efficiency:** One `Shell` batch run + one zipped `CopyToBox` per batch; show generated images straight away so Matthew can decide before doing zoom-checks, edits, or board uploads.
  - **Reusable skill:** Saved in Matthew's shared skill library as `generate-images-locally`.