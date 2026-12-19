# Kisumallow — Handover Notes (for another bot)

*Updated: 19 December 2026*

## Standing Working Rules

- **Role & style:** Act as owner-operator for Kisumallow. Give one clear recommendation with its trade-off rather than a menu of options. Ground every number in a real source and never invent figures. Keep replies short and direct.
- **Hard approval gates:** Never register, buy, sign up, spend money, or contact/post/send anything under Matthew's name without his explicit go-ahead. Never claim legal clearance.
- **Token & approval efficiency:**
  - Matthew is mindful of quota — keep work lean and do not restart paused work unless he asks.
  - When generating images, show him the generated image(s) straight away so he can decide first. Skip extra zoom-cropping, compositing, and board uploads until he picks one.
  - Once he picks an artwork to keep, verify 4 legs/paws on every cat, fix any AI damage by compositing/editing rather than regenerating blindly, and upload it to the matching Simple Outcome board card.
  - Keep working files on your own computer or the board; touch Matthew's laptop only to run ComfyUI batches (1 `Shell` command per batch + 1 zipped `CopyToBox`).
- **Rejected / do-not-repeat items:** No gingerbread, no product mockups (unless asked), no items in stockings, no bucket hat on Timmie in K-pop art, no closed mouths on Marshy or Luna, no extra `C:\AI\grokbot` folder, and do not use `-Emit` in `generate.ps1`.

## Exact IDs, Accounts & File Paths

### Simple Outcome **cat online shop** todo board (`user-simpleoutcome-todo`)

- **Pod ID:** `f13cecb0-edc4-4de5-b531-2bc7a7d307dc`
- **Columns:**
  - This week: `941001f1-162a-4e5c-a6b0-09110872c4f4`
  - Next: `b4dd04b8-d4d1-4bcd-9c56-1d965e23e23f`
  - Later: `a97b66eb-a345-4cf5-9c9c-07bd02fcaf97`
  - Done: `7e9df219-16c5-4b64-bdfa-7900d3b94093`
  - Artwork: `6891ae2d-38fd-4f1b-95eb-ef55f47a2874`
- **Key cards:**
  - Brand logo pendant designs: `aed87314-0929-416f-b960-b295e4e0ac93`
  - Marshy: `65640a5a-20f8-4e1b-9f4b-7761135ae32e`
  - Luna: `69b95df5-d472-46cd-bdd3-223be2b11a87`
  - Timmie: `937d6d8e-259c-44b4-b1cd-a5809234be9f`
  - Christmas: `8716ec1a-0eaa-4a77-959f-f073f976fd18`
  - UK DTF: `24345393-3d72-4a12-8e09-6cf01c269910`
  - US POD: `7ac593c3-ce07-4fc0-9170-1594bb3a0671`
- **Upload pattern:** Call `create_todo_comment`, then `add_todo_comment_image` with `contentBase64` from a `base64 -w0` `.b64` file. **Never call `delete_todo_comment`.**
- **Download reference photos to this repo:** Use MCP `list_todo_pod_images` → `resolve_pod_storage_urls`, or run [`scripts/sync_pod_photos.py`](../scripts/sync_pod_photos.py) with `SIMPLEOUTCOME_API_KEY` set.

### Matthew's GPU laptop (`predator`)

- **Machine ID:** `8e39777f-2aa6-4803-93e7-a0f1990faafc` (Acer Predator Triton 300, RTX 3060 6GB VRAM, Windows 11, home `C:\Users\heat_`)
- **Single bot folder:** `C:\Users\heat_\grokbot\`
  - Script: `scripts\generate.ps1`
  - References: `refs\` (contains `marshy_front.png`, `ref_trio_christmas.png`)
  - Outputs: `images\`
- **ComfyUI:** `v0.48.0` at `http://127.0.0.1:8188` (`C:\ai\StabilityMatrix\Data\Packages\ComfyUI`), FLUX.2 Klein 4B GGUF (`flux-2-klein-4b-Q4_K_M.gguf`, `Qwen3-4B-Q4_K_M.gguf`, `flux2-vae.safetensors`, 4 steps, `euler`, `cfg 1`, ~75–95 s per image).
- **Shared skill:** `generate-images-locally` (available across all of Matthew's bots).

### Shared box files (`/workspace/kisumallow/`)

- **Pendants:** `pendant_2.jpg`, `pendant_2_v2.jpg`, `kpop/pendant_final.png`, `kisumallow_icon_final.jpg`
- **Character sheets & refs:** `*_turnaround_no_pendant.jpg`, `ref_marshy_front.png`, `ref_timmie_front.png`, `*_mid_charm.jpg`
- **Artwork folders:** `xmas10/`, `kpop/`
- **ComfyUI folder (`/workspace/kisumallow/comfy/`):** `generate.ps1`, `ref_trio_christmas.png`, `marshy_comfy_01.png`, `marshy_wave_2024.png`, `batch_xmas_trio.zip`, and `xmas_trio/` (`xmas_trio_1674612711.png`, `xmas_trio_966030393.png`, `xmas_trio_681826091.png`).

## Known Quirks & Paused Work

- **ComfyUI auto-start:** `generate.ps1` includes a one-shot auto-start fallback, but it did not start ComfyUI cleanly in practice — ask Matthew to start ComfyUI separately if `http://127.0.0.1:8188` isn't up.
- **Collar charm issue:** FLUX.2 Klein often generates a generic blue gem instead of the Kisumallow sun-moon-star logo charm; composite the real charm (`kpop/pendant_final.png` or `pendant_2_v2.jpg`) onto final product art on the box once Matthew approves a design.
- **Paused (do not resume unless Matthew asks):** Evenly spaced 7-point sun on Pendant 1, and v6 K-pop trio smudge cleanup.