# LAW-0027 independent figure extraction

Use the native Figure 2 raster in the NIST PDF with SHA-256 `e687c386989c820f171aca25fe0f55165c19506a144609efe83f4f16178d5d7b`. Record native pixel coordinates in the original 1428 × 1086 raster, with y increasing downward. Use the inset once for the first three velocity settings and the main panel for the other four in ascending speed order. Read the measurement centers and their statistical vertical caps. Exclude the fitted curve. Preserve enough source or a digitizing log for a third reader to reproduce your choices.

Give the reader a unique identifier. Describe the method and source exposure. Use `schema` equal to `LAW-0027-ordinate-reader-1` and the source PDF’s `source_sha256`. For each of `axes.inset` and `axes.main`, provide two widely separated labeled ticks as `[[native_y_px, fractional_frequency], [native_y_px, fractional_frequency]]`. Express tick values as dimensionless fractional shifts, including the printed axis multiplier. Record the native y pixel of each tick center. Keep `settings` as seven uniquely numbered records.

| Field per setting | Contents |
|---|---|
| `setting`, `panel` | Integer 1 through 7, followed by `inset` or `main` |
| `x_px`, `center_y_px` | Native measurement center. A missing y may be `null` with status `unbounded`. The known x identifies the setting. |
| `marker_radius_px` | Vertical marker radius in native pixels |
| `cap_top_y_px`, `cap_bottom_y_px` | Each cap’s native y, or `[min_px,max_px]` bounding its location. Use `null` for an unbounded endpoint. The top cap has smaller y. |
| `bar_status` | `resolved` when both caps extend strictly beyond the marker radius. Use `bounded` with a justified enclosing range for any buried cap. Use `unbounded` for a bar lacking a defensible enclosure. |
| `note` | Give the evidence for enclosed/ambiguous caps. Identify overlaps, clipping or ambiguous marks. |

Commit the exact JSON byte SHA-256 and your method before comparing extractions. Keep the original record even if a later reading differs. A reader sending their own extraction before seeing the other reading can provide an independent check of digitization. The underlying published data remain retrospective.
