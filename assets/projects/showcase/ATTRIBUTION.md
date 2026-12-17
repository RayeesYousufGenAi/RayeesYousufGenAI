# Project showcase assets

The cards are generated using profile README project descriptions, self-hosted brand vectors from [Tech Matrix sources](../../icons/tech-matrix/sources.json), and Lucide line icons. The technology brand artwork credits and licenses are in [Tech Matrix ATTRIBUTION](../../icons/tech-matrix/ATTRIBUTION.md). Brand marks remain the property of their respective owners and do not indicate endorsement.

The project and status glyph vectors in `project-icons.json` are from [Lucide](https://github.com/lucide-icons/lucide), licensed under the terms in [LUCIDE-LICENSE.txt](LUCIDE-LICENSE.txt). The original cards and styling use these vectors without remote asset calls.

## Regenerate

From repository root: `node scripts/animations/generate_project_showcase.mjs`. Edit `catalog.json` to change content; after editing, keep the clickable links, alt text, and text version in README.md in sync. No API, Node dependencies or third-party service is required. Cards have a static base, and the subtle animated edge uses reduced-motion support. No claims about repository metrics are generated.
