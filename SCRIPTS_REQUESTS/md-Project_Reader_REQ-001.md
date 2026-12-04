<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# md-Project_Reader REQ-001

| Key | Value |
|---|---|
| ID | md-Project_Reader REQ-001 |
| Date | 2026-12-03 22:27 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Scripts | `record_core.py` (1.1.0, SCR-1.2) |
| Request | Keep only parsing and the format checks in `record_core.py`. Move the display code out: `to_html` and its helpers (`inline_to_html`, `block_to_html`, `_table_to_html`, `_list_to_html`, `_loose_to_html`, `_plain_to_html`, `anchor_name`, `order_anchor_name`, `note_anchor_name`), `search`, `visible_lines`, the sorting (`natural_key`, `sort_link`, `parse_sort_link`, `next_sort`, `sorted_rows`, `SORT_SCHEME`, the `ORDER_*` and `ARROW_*` constants), `id_link`, `parse_id_link`, `side_files` and `outline`. md-Project Reader keeps these in its own module. Keep `id_index`, `visible_text` and `why_not_a_record`: `record_check.py`, `contents_build.py` or `checkpoint_check.py` use them [V] grep of SCR-1.2. Results of the three scripts must not change. |
| Reason | `md_project_reader_core.py` 0.16.0 is a copy of `record_core.py` (about 3,001 of 3,115 code lines the same) [V] diff 2026-12-03 21:57, so every format change is written twice, and it is already behind 1.1.0 (rule 15b). After the split the reader imports `record_core.py` and keeps only its display code, so a new SCR version reaches it as one file copy. |
| Project ref | R-163 |
| State | Open **Amended 2026-12-03 22:43** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-023 **Amended 2026-12-03 22:43** by Claude (Opus 5.5): Done: SCR-1.3, commit `453ed55b1cd425a733419dcf5fe6749fe19645c8` |
| Answer | none **Amended 2026-12-03 22:43** by Claude (Opus 5.5): `record_core.py` 2.0.0 (SCR-1.3) keeps parsing and the format checks; every name listed is removed, with the helpers only they used and `main`. `id_index`, `visible_text`, `why_not_a_record`, `section_at`, `open_items`, `row_state` and the old checkpoint check stay. Script output is byte-identical to SCR-1.2 on all 80 cases (AIUPR_Scripts UPD-024). |
