# Figure export notes

Record plotting package and version, source-data path or immutable identifier, transformation code, dimensions, units, fonts, and export parameters. Prefer vector output for line art and text; raster output may be appropriate for microscopy or other pixel data.

- SVG: useful for editable vector graphics; inspect fonts and clipping in a target viewer.
- PDF: useful for publication workflows; embed fonts where renderer supports it and inspect page bounds.
- PNG: state pixel dimensions or DPI and physical size. Do not label an export high-resolution without checking its actual dimensions.
- Use a colorblind-safe palette appropriate to variable type. Redundant shape/line encodings help grayscale and color-vision accessibility.
- Keep data and plotting scripts separate from final rendered assets. Never alter data solely to improve appearance.

A publication-ready claim requires checking labels, scale, uncertainty, caption, legibility at intended size, and agreement with the source data.