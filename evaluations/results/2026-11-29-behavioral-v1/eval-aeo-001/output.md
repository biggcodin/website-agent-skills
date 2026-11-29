# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T18:15:34Z_

---

## Direct answer
Image compression is the process of reducing file size while maintaining acceptable visual quality. To compress images for the web, choose the right format (JPEG for photos, PNG for graphics), adjust quality settings to 70-85%, resize dimensions to match display requirements, and use optimization tools to remove unnecessary metadata without sacrificing visual clarity.

## Steps
1. Choose the appropriate image format based on content type (JPEG for photographs, PNG for graphics with transparency, WebP for modern browsers).
2. Resize images to match their display dimensions using an image editor or online tool to avoid serving larger files than necessary.
3. Adjust quality/compression settings to 70-85% for JPEGs or use lossless compression for PNGs to balance file size and visual quality.
4. Run images through optimization tools like ImageOptim, TinyPNG, or Squoosh to further reduce file size without quality loss.
5. Remove unnecessary metadata (EXIF data, color profiles) that doesn't affect web display but adds to file size.
6. Implement responsive images with srcset to serve appropriately sized images based on user device and screen size.
7. Test compressed images across different browsers and devices to ensure visual quality remains acceptable.

## Details
- **Tools**: Use dedicated tools like ImageOptim (desktop), TinyPNG (online), or WordPress plugins like Smush or ShortPixel for automated optimization.
- **Formats**: Modern options include WebP (superior compression) and AVIF (best compression, limited browser support), while JPEG and PNG remain universally compatible.
- **Common pitfalls**: Over-compressing causing visible artifacts, forgetting to resize dimensions, and not testing images on actual devices where compression effects may be more noticeable.
