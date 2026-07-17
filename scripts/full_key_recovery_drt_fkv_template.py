from __future__ import annotations

from pathlib import Path
from typing import Any

TARGET_WIDTH_IN = 13.333


def build_full_key_recovery_drt_fkv_evidence_chain_scene(
    image_path: Path,
    width: int,
    height: int,
    ocr_items: list[dict[str, Any]],
    *,
    title: str | None = None,
) -> dict[str, Any]:
    bw, bh = 1024.0, 765.0
    canonical_title = "Unified Full-Key Recovery and DRT-FKV"
    requested_title = str(title or "").strip()
    requested_title_key = requested_title.casefold()
    display_title = (
        requested_title
        if "full-key recovery" in requested_title_key and "drt-fkv" in requested_title_key
        else canonical_title
    )
    sx = lambda value: value * width / bw
    sy = lambda value: value * height / bh
    sb = lambda x, y, w, h: [round(sx(x), 2), round(sy(y), 2), round(sx(x + w), 2), round(sy(y + h), 2)]
    fonts = ["Arial", "Aptos", "Calibri", "Microsoft YaHei UI"]
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []

    def node(node_id, kind, x, y, w, h, text="", *, fill="#FFFFFF", line="#222222", size=7.0,
             weight="regular", z=30, cid=None, rounding=0.04, dash="solid", color="#111111", align=1, **extra):
        item = {
            "id": node_id, "type": kind, "x": sx(x), "y": sy(y), "w": sx(w), "h": sy(h), "z": z,
            "text": text, "source_bbox_px": sb(x, y, w, h), "allow_overlap": True,
            "style": {
                "fill": fill, "line": line, "line_weight_pt": 0.9, "line_dash": dash,
                "text_color": color, "font_family_candidates": fonts, "font_role": "ui_sans",
                "font_size_pt": size, "font_weight": weight, "text_fit": "shrink_to_fit",
                "min_font_size_pt": 3.8, "text_margin_in": 0.01, "rounding_in": rounding,
                "text_align": align, "vertical_align": 1,
            },
        }
        if cid:
            item["container_id"] = cid
        item.update(extra)
        nodes.append(item)
        return item

    def text(node_id, x, y, w, h, value, *, size=7.0, weight="regular", cid=None, align=1, color="#111111", z=88):
        item = node(node_id, "text_block", x, y, w, h, value, fill="none", line="none", size=size,
                    weight=weight, cid=cid, align=align, color=color, z=z, rounding=0.0)
        item["style"]["text_margin_in"] = 0.0
        return item

    def container(node_id, x, y, w, h, *, fill, cid=None, line="none", z=3, rounding=0.09):
        return node(node_id, "group_container", x, y, w, h, "", fill=fill, line=line, size=1,
                    cid=cid, z=z, rounding=rounding)

    def rounded(node_id, x, y, w, h, value="", *, fill="#FFFFFF", cid=None, size=7.0, weight="regular",
                line="#222222", z=35, dash="solid", color="#111111"):
        return node(node_id, "rounded_process", x, y, w, h, value, fill=fill, line=line, size=size,
                    weight=weight, cid=cid, z=z, rounding=0.05, dash=dash, color=color)

    def pill(node_id, x, y, w, h, value, *, fill="#F4F4F4", cid=None, size=5.7, line="#777777", color="#111111"):
        item = node(node_id, "text_pill", x, y, w, h, value, fill=fill, line=line, size=size,
                    cid=cid, z=42, rounding=0.045, color=color)
        item["style"].update({"line_weight_pt": 0.6, "text_margin_in": 0.003})
        return item

    def vector(node_id, x, y, w, h, entries, *, fills, cid=None, orientation="horizontal", size=5.2, gap=0.004):
        item = node(node_id, "feature_vector_stack", x, y, w, h, "", fill="none", line="none", cid=cid, z=43)
        item.update({"orientation": orientation, "count": len(entries), "entries": entries,
                     "cell_fills": fills, "cell_gap_in": gap})
        item["style"].update({"cell_fill": fills[0], "cell_line": "#333333", "cell_line_weight_pt": 0.55,
                              "cell_font_size_pt": size, "cell_min_font_size_pt": 3.5,
                              "cell_text_margin_in": 0.0, "cell_rounding_in": 0.005})
        return item

    def wave(node_id, x, y, w, h, *, cycles, cid=None):
        return node(node_id, "wave_signal", x, y, w, h, "", fill="none", line="#3E566B", cid=cid, z=45,
                    cycles=cycles, point_count=42)

    def stacked(node_id, x, y, w, h, value="", *, fill="#E6E6E6", cid=None, layers=5, size=5.5):
        return node(node_id, "stacked_process", x, y, w, h, value, fill=fill, line="#333333", cid=cid,
                    z=43, size=size, layers=layers, stack_dx_in=-0.03, stack_dy_in=0.022)

    def grid(node_id, x, y, w, h, rows, cols, *, cid=None, colors=None):
        colors = colors or ["#FFFFFF", "#E5F0DD", "#F2D8CC"]
        colored = [[r, c, colors[(r * 3 + c * 5) % len(colors)]] for r in range(rows) for c in range(cols)]
        item = node(node_id, "grid_matrix", x, y, w, h, "", fill="none", line="#333333", cid=cid, z=41)
        item.update({"rows": rows, "cols": cols, "colored_cells": colored})
        item["style"].update({"cell_fill": "#FFFFFF", "grid_line": "#333333", "grid_line_weight_pt": 0.45})
        return item

    def edge(edge_id, x1, y1, x2, y2, *, route="straight", points=None, arrow=True, color="#222222",
             weight=1.0, dash="solid", kind=None, diagonal=False):
        etype = kind or ("line_segment" if not arrow else ("lane_arrow" if route in {"horizontal", "vertical"} else "arrow_connector"))
        item = {"id": edge_id, "type": etype, "from_point": [sx(x1), sy(y1)], "to_point": [sx(x2), sy(y2)],
                "route": route, "z": 68, "allow_cross_container": True, "allow_direct_cross_container": True,
                "style": {"line": color, "line_weight_pt": weight, "line_dash": dash,
                          "end_arrow": "triangle" if arrow else "none", "arrow_size": "small"}}
        if points:
            item["points"] = [[sx(px), sy(py)] for px, py in points]
            if route in {"orthogonal", "hv", "vh"}:
                item["orthogonalize_points"] = True
        if diagonal:
            item["allow_diagonal"] = True
        edges.append(item)
        return item

    node("page_background", "page_background", 0, 0, bw, bh, "", fill="#FFFFFF", line="none", z=0)
    container("attack_protocol_region", 10, 35, 358, 324, fill="#F6D8C6", rounding=0.10, z=2)
    container("scoring_engines_region", 409, 35, 605, 324, fill="#DCEBF7", rounding=0.10, z=2)
    container("full_key_recovery_region", 10, 367, 1004, 201, fill="#DFF1E1", rounding=0.08, z=2)
    container("evidence_chain_region", 10, 576, 1004, 188, fill="#ECEAF2", rounding=0.08, z=2)
    text("figure_title", 344, 3, 338, 28, display_title, size=14, weight="bold")
    text("attack_title", 29, 39, 315, 24, "1. Attack Protocol & Target Construction", size=12, weight="bold", align=0, cid="attack_protocol_region")
    text("scoring_title", 417, 39, 390, 24, "2. Local Candidate-Scoring Engines", size=12, weight="bold", align=0, cid="scoring_engines_region")
    text("recovery_title", 19, 371, 315, 25, "3. Unified Full-Key Recovery + FKV", size=12, weight="bold", align=0, cid="full_key_recovery_region")
    text("evidence_title", 19, 581, 260, 24, "DRT-FKV Evidence Chain", size=12, weight="bold", align=0, cid="evidence_chain_region")
    text("evidence_subtitle", 19, 601, 270, 17, "Evaluation layer - not an attack algorithm", size=7.4, align=0, cid="evidence_chain_region")

    # 1. Attack protocol and target construction.
    container("implementation_panel", 20, 66, 134, 98, fill="#FFFDFC", line="#222222", cid="attack_protocol_region", z=9, rounding=0.055)
    text("implementation_title", 28, 70, 116, 34, "SPECK-32/64\nImplementations", size=8.6, weight="bold", cid="implementation_panel")
    rounded("chip_core", 42, 109, 27, 24, fill="#A7A7A7", cid="implementation_panel", z=48)
    rounded("masked_core", 100, 107, 28, 25, fill="#777777", cid="implementation_panel", z=48)
    node("masked_dot_a", "ellipse_node", 104, 111, 4, 4, "", fill="#222222", line="#222222", cid="implementation_panel", z=52)
    node("masked_dot_b", "ellipse_node", 120, 124, 4, 4, "", fill="#222222", line="#222222", cid="implementation_panel", z=52)
    text("unprotected_label", 23, 140, 63, 20, "Unprotected", size=6.8, cid="implementation_panel")
    text("masked_label", 85, 136, 61, 25, "Two-share\nmasked", size=6.6, cid="implementation_panel")
    for i, yy in enumerate((109, 114, 119, 124, 129)):
        edge(f"chip_pin_left_{i}", 38, yy, 42, yy, arrow=False, weight=0.7)
        edge(f"chip_pin_right_{i}", 69, yy, 73, yy, arrow=False, weight=0.7)

    container("trace_panel", 20, 172, 135, 107, fill="#FFFDFC", line="#222222", cid="attack_protocol_region", z=9, rounding=0.055)
    text("trace_title", 28, 174, 112, 20, "Power traces X(t)", size=8.2, weight="bold", cid="trace_panel")
    wave("trace_wave_a", 31, 197, 106, 12, cycles=4, cid="trace_panel")
    wave("trace_wave_b", 31, 210, 106, 11, cycles=5.5, cid="trace_panel")
    wave("trace_wave_c", 31, 223, 106, 11, cycles=7, cid="trace_panel")
    text("trace_bits", 32, 232, 103, 13, "011001001011010011001010...", size=4.0, cid="trace_panel")
    text("plaintext_label", 34, 246, 61, 20, "Plaintext", size=7, align=0, cid="trace_panel")
    pill("plaintext_pill", 98, 244, 34, 19, "P", fill="#FAF8F0", size=7.5, cid="trace_panel")
    text("ciphertext_label", 34, 262, 61, 17, "Ciphertext", size=7, align=0, cid="trace_panel")
    pill("ciphertext_pill", 98, 259, 34, 18, "C", fill="#FAF8F0", size=7.5, cid="trace_panel")

    container("protocol_panel", 20, 288, 135, 61, fill="#FFFDFC", line="#222222", cid="attack_protocol_region", z=9, rounding=0.055)
    text("protocol_title", 54, 290, 66, 19, "Protocol", size=8.2, weight="bold", cid="protocol_panel")
    rounded("fixed_key_box", 30, 310, 47, 34, "Fixed\nkey", fill="#E6E6DF", size=7, cid="protocol_panel")
    rounded("random_keys_box", 87, 310, 52, 34, "Random\nkeys", fill="#E1EFE2", size=7, cid="protocol_panel")
    container("leave_one_out_panel", 157, 289, 101, 60, fill="#FFFDFC", line="#222222", cid="attack_protocol_region", z=9, rounding=0.055)
    text("leave_one_out_title", 161, 292, 94, 18, "Leave-one-key-out", size=7.4, weight="bold", cid="leave_one_out_panel")
    stacked("leave_one_out_keys", 177, 312, 58, 27, "...", fill="#F3EBCB", layers=6, size=8, cid="leave_one_out_panel")
    rounded("round_state", 169, 190, 93, 57, "Round-state\nreconstruction", size=8.2, weight="bold", cid="attack_protocol_region")
    container("target_bytes_panel", 275, 145, 84, 133, fill="#FFFDFC", line="#222222", cid="attack_protocol_region", z=9, rounding=0.055)
    text("target_bytes_title", 284, 150, 66, 33, "Eight\ntarget bytes", size=8, weight="bold", cid="target_bytes_panel")
    for round_id, yy in ((0, 184), (1, 208), (3, 232)):
        text(f"target_r{round_id}", 281, yy, 18, 18, f"R{round_id}:", size=6.8, align=0, cid="target_bytes_panel")
        vector(f"target_r{round_id}_values", 302, yy - 2, 47, 20, ["lo", "hi"], fills=["#E4F2DF", "#F7DCCB"], size=6.8, cid="target_bytes_panel")
    text("target_formula", 281, 255, 70, 20, "(R0-R3) × {lo, hi}", size=5.5, cid="target_bytes_panel")
    text("boundary_hypotheses", 365, 171, 44, 64, "Traces\n+ target\nhypot-\ntheses", size=6.5, cid="attack_protocol_region")
    text("unseen_protocol_label", 260, 305, 104, 36, "Unseen-key\nevaluation protocol", size=6.5, cid="attack_protocol_region")
    edge("implementation_to_round", 154, 116, 169, 207, route="orthogonal", points=[[162, 116], [162, 207]])
    edge("trace_to_round", 155, 218, 169, 218, route="horizontal")
    edge("leave_out_to_round", 207, 289, 214, 247, route="vertical")
    edge("round_to_target", 262, 218, 275, 218, route="horizontal", weight=1.1)

    # 2. Local candidate-scoring engines.
    for pid, y, h in (("score_engine_a", 66, 94), ("score_engine_b", 168, 93), ("score_engine_c", 268, 79)):
        container(pid, 426, y, 378, h, fill="#FFFDFC", line="#222222", cid="scoring_engines_region", z=9, rounding=0.055)
    text("score_a_title", 432, 69, 128, 19, "A. IS/MPOI-CPA", size=8.4, weight="bold", align=0, cid="score_engine_a")
    text("score_a_subtitle", 447, 86, 266, 16, "Unprotected / residual first-order leakage", size=6.5, align=0, cid="score_engine_a")
    rounded("signed_corr", 444, 107, 76, 42, "Signed-\ncorrelation", size=6.2, cid="score_engine_a")
    rounded("negative_polarity", 529, 105, 72, 44, "Fixed\nnegative\npolarity", fill="#F4F4F4", size=5.9, cid="score_engine_a")
    rounded("topk_pois", 611, 103, 70, 20, "Top-k POIs", fill="#F4F4F4", size=6, cid="score_engine_a")
    rounded("multi_poi", 611, 127, 70, 24, "Multi-POI\naggregation", fill="#F4F4F4", size=5.8, cid="score_engine_a")
    grid("candidate_score_grid", 700, 105, 88, 42, 3, 8, cid="score_engine_a")
    text("candidate_score_label", 700, 140, 89, 19, "candidate scores\nnegative-correlation", size=4.8, cid="score_engine_a")

    text("score_b_title", 432, 171, 155, 19, "B. Second-order CPA", size=8.4, weight="bold", align=0, cid="score_engine_b")
    text("score_b_subtitle", 447, 187, 228, 17, "Two-share masked diagnostics", size=6.5, align=0, cid="score_engine_b")
    wave("sampled_positions_wave", 443, 209, 70, 18, cycles=4, cid="score_engine_b")
    text("sampled_positions_label", 438, 226, 78, 27, "Sampled time\npositions", size=5.7, cid="score_engine_b")
    rounded("local_leakage", 527, 205, 58, 46, "Sampled\nlocal leakage\nfeatures", fill="#F4F4F4", size=5.6, cid="score_engine_b")
    rounded("centered_square", 594, 203, 121, 20, "Centered square", fill="#F4F4F4", size=6, cid="score_engine_b")
    rounded("snr_pair_product", 594, 226, 121, 25, "SNR-local pair product\nSecond-order correlation", fill="#F4F4F4", size=5.5, cid="score_engine_b")
    pill("snr_metric", 733, 176, 55, 18, "SNR", cid="score_engine_b")
    pill("welch_metric", 733, 197, 55, 18, "Welch |t|", cid="score_engine_b")
    rounded("poi_consistency", 731, 220, 59, 31, "POI\nconsistency", fill="#F4F4F4", size=5.8, cid="score_engine_b")

    text("score_c_title", 432, 271, 142, 19, "C. SCP-DL-SCA", size=8.4, weight="bold", align=0, cid="score_engine_c")
    text("score_c_subtitle", 447, 287, 225, 16, "Unprotected + masked profiling", size=6.4, align=0, cid="score_engine_c")
    rounded("poi_window", 439, 306, 78, 34, "POI-centered\nwindow (w = 32)", fill="#F4F4F4", size=5.7, cid="score_engine_c")
    rounded("id_hw_labels", 527, 306, 58, 34, "ID / HW\nlabels", fill="#F4F4F4", size=6, cid="score_engine_c")
    rounded("compact_scorer", 594, 304, 112, 37, "Compact MLP/CNN\nmodern 1D scorer", fill="#F4F4F4", size=5.7, cid="score_engine_c")
    rounded("posterior_score", 719, 304, 72, 37, "Posterior\nlog-likelihood", fill="#F4F4F4", size=5.7, cid="score_engine_c")

    container("unified_candidate_panel", 846, 127, 158, 165, fill="#FFFDFC", line="#222222", cid="scoring_engines_region", z=9, rounding=0.055)
    text("unified_candidate_title", 861, 131, 128, 33, "Unified\nbyte-candidate scores", size=8.2, weight="bold", cid="unified_candidate_panel")
    candidate_heads = (("R0:lo", "#E4F2DF"), ("R0:hi", "#E4F2DF"), ("R1:lo", "#E8EDF0"), ("R3:hi", "#E8EDF0"))
    for i, (x, candidate_head) in enumerate(zip((856, 892, 928, 964), candidate_heads)):
        label, fill = candidate_head
        vector(f"candidate_r{i}", x, 169, 31 if i < 3 else 30, 48, [label, "•", "•", "•"], fills=[fill] * 4,
               orientation="vertical", size=4.8, cid="unified_candidate_panel")
    stacked("candidate_rank_stack", 900, 225, 58, 40, fill="#E7EED8", layers=7, cid="unified_candidate_panel")
    text("candidate_count_label", 862, 269, 125, 18, "256 candidates per byte", size=6.2, cid="unified_candidate_panel")

    edge("hypotheses_to_score_bus", 359, 211, 410, 211, route="horizontal", arrow=False, weight=1.1)
    edge("score_bus_to_a", 410, 211, 426, 112, route="orthogonal", points=[[417, 211], [417, 112]])
    edge("score_bus_to_b", 410, 211, 426, 214, route="horizontal")
    edge("score_bus_to_c", 410, 211, 426, 313, route="orthogonal", points=[[417, 211], [417, 313]])
    for eid, x1, y1, x2, y2 in (("a1", 520, 128, 529, 128), ("a2", 601, 128, 611, 113), ("a3", 646, 123, 646, 127),
                                      ("a4", 681, 139, 700, 126), ("b1", 513, 218, 527, 228), ("b2", 585, 228, 594, 213),
                                      ("b3", 654, 223, 654, 226), ("b4", 715, 238, 731, 236), ("c1", 517, 323, 527, 323),
                                      ("c2", 585, 323, 594, 323), ("c3", 706, 323, 719, 323)):
        edge(f"score_flow_{eid}", x1, y1, x2, y2, route="horizontal")
    edge("score_a_to_unified", 804, 112, 846, 176, route="orthogonal", points=[[820, 112], [820, 176]])
    edge("score_b_to_unified", 804, 214, 846, 214, route="horizontal")
    edge("score_c_to_unified", 804, 313, 846, 252, route="orthogonal", points=[[820, 313], [820, 252]])
    edge("unified_scores_down", 925, 292, 925, 367, route="vertical", weight=1.1)

    # 3. Unified full-key recovery and FKV.
    text("ranked_lists_title", 26, 398, 82, 31, "8 ranked\nbyte lists", size=7.4, weight="bold", cid="full_key_recovery_region")
    container("ranked_byte_lists", 20, 432, 81, 79, fill="#FFFDFC", line="#222222", cid="full_key_recovery_region", z=9, rounding=0.055)
    vector("ranked_rows", 28, 441, 64, 61, [f"R{i}  ▬" for i in range(8)], fills=["#E5F0DD"] * 8,
           orientation="vertical", size=4.8, gap=0.002, cid="ranked_byte_lists")
    text("fusion_title", 136, 398, 90, 31, "Low / high\nbyte fusion", size=7.4, weight="bold", cid="full_key_recovery_region")
    container("low_high_fusion", 126, 434, 97, 76, fill="#FFFDFC", line="#222222", cid="full_key_recovery_region", z=9, rounding=0.055)
    pill("fusion_lo_input", 137, 459, 32, 28, "lo", fill="#E4F2DF", size=7.2, cid="low_high_fusion")
    pill("fusion_lo_output", 181, 438, 31, 24, "lo", fill="#E4F2DF", size=7, cid="low_high_fusion")
    pill("fusion_hi_output", 181, 478, 31, 24, "hi", fill="#F7DCCB", size=7, cid="low_high_fusion")
    edge("fusion_internal_lo", 169, 473, 181, 450, route="orthogonal", points=[[175, 473], [175, 450]], weight=0.8)
    edge("fusion_internal_hi", 169, 473, 181, 490, route="orthogonal", points=[[175, 473], [175, 490]], weight=0.8)
    for i, yy in enumerate((405, 441, 477, 513)):
        pill(f"round_candidate_r{i}", 273, yy, 31, 29, f"R{i}", fill="#E4F2DF", size=7.2, cid="full_key_recovery_region")

    container("candidate_fusion_panel", 355, 397, 132, 153, fill="#FFFDFC", line="#222222", cid="full_key_recovery_region", z=9, rounding=0.055)
    text("candidate_fusion_title", 367, 401, 108, 30, "Candidate fusion /\nbounded search", size=7.5, weight="bold", cid="candidate_fusion_panel")
    node("candidate_funnel", "polygon_node", 367, 431, 108, 70, "", fill="#E9E4F0", line="#222222", cid="candidate_fusion_panel",
         z=40, points=[[0.0, 0.0], [0.92, 0.26], [1.0, 0.50], [0.92, 0.74], [0.0, 1.0]])
    stacked("candidate_search_stack", 454, 451, 18, 37, fill="#D9D9D9", layers=5, cid="candidate_fusion_panel")
    text("candidate_search_note", 365, 514, 112, 29, "R3 candidate search\nif top-1 is insufficient", size=5.7, cid="candidate_fusion_panel")
    for i, yy in enumerate((438, 447, 456, 465, 474, 483, 492, 501)):
        edge(f"fusion_fan_line_{i}", 368, yy, 455, 469, arrow=False, weight=0.55, diagonal=True)

    text("inverse_schedule_title", 516, 397, 102, 31, "Inverse key\nschedule (InvKS)", size=7.4, weight="bold", cid="full_key_recovery_region")
    container("inverse_schedule_panel", 515, 431, 97, 78, fill="#FFFDFC", line="#222222", cid="full_key_recovery_region", z=9, rounding=0.055)
    vector("inverse_schedule_rows", 536, 441, 53, 42, [f"R{i}  →" for i in range(4)], fills=["#F0F0F0"] * 4,
           orientation="vertical", size=5.3, gap=0.003, cid="inverse_schedule_panel")
    text("inverse_schedule_note", 523, 481, 80, 25, "Precise deterministic\nschedule blocks", size=5.4, cid="inverse_schedule_panel")
    text("master_candidates_title", 632, 397, 96, 31, "64-bit\nmaster-key candidates", size=7.4, weight="bold", cid="full_key_recovery_region")
    stacked("master_key_candidates", 649, 432, 69, 54, fill="#CFE4C8", layers=6, cid="full_key_recovery_region")
    rounded("derived_round_keys", 630, 509, 98, 51, "22 derived\nround keys\n22 / 22 correct", fill="#FFFDFC", size=6.4, weight="bold", cid="full_key_recovery_region")

    container("full_key_verification", 746, 397, 140, 144, fill="#FFFDFC", line="#222222", cid="full_key_recovery_region", z=9, rounding=0.055)
    text("fkv_title", 759, 401, 115, 23, "Full-Key Verification", size=8, weight="bold", cid="full_key_verification")
    text("fkv_validation", 758, 424, 116, 23, "Held-out validation-set", size=6.5, cid="full_key_verification")
    text("fkv_pairs", 770, 447, 91, 44, "(P1, C1)\n(P2, C2)\n...\n(Pm, Cm)", size=6.5, cid="full_key_verification")
    text("fkv_equation", 771, 493, 91, 27, "Eₖ(Pₙ) = Cₙ", size=7, cid="full_key_verification")
    container("verified_master_key", 934, 424, 70, 75, fill="#E3F1DF", line="#4F8A45", cid="full_key_recovery_region", z=9, rounding=0.055)
    text("verified_master_key_title", 937, 427, 64, 47, "Verified\n64-bit\nMaster Key", size=7.5, weight="bold", cid="verified_master_key")
    pill("full_key_success", 944, 472, 50, 22, "Full-key\nsuccess", fill="#D9EDCE", line="#4F8A45", size=5.8, cid="verified_master_key")
    text("pass_label", 891, 427, 36, 19, "Pass", size=7, weight="bold", color="#3B7D32", cid="full_key_recovery_region")
    text("fail_label", 892, 487, 34, 19, "Fail", size=7, weight="bold", color="#B04A3F", cid="full_key_recovery_region")
    text("test_next_label", 882, 500, 48, 30, "Test next\ncandidate", size=5.8, cid="full_key_recovery_region")
    text("forward_audit_label", 541, 511, 90, 48, "Forward key\nschedule\naudit", size=6.4, weight="bold", cid="full_key_recovery_region")
    rounded("only_fkv_pass", 746, 542, 258, 23, "Only an FKV pass counts as full-key recovery.", fill="#CFE6CA", line="none",
            size=6.7, weight="bold", cid="full_key_recovery_region")

    edge("ranked_to_fusion", 101, 471, 126, 471, route="horizontal", weight=1.1)
    for i, (ya, yb) in enumerate(((448, 419), (461, 455), (481, 491), (496, 527))):
        edge(f"fusion_to_r{i}", 223, ya, 273, yb, route="orthogonal", points=[[245, ya], [245, yb]])
    for i, (ya, yb) in enumerate(((419, 438), (455, 455), (491, 491), (527, 511))):
        edge(f"r{i}_to_search", 304, ya, 355, yb, route="orthogonal", points=[[332, ya], [332, yb]])
    edge("search_to_inverse", 487, 470, 515, 470, route="horizontal", weight=1.1)
    edge("inverse_to_master", 612, 470, 649, 459, route="horizontal", weight=1.1)
    edge("master_to_fkv", 718, 459, 746, 459, route="horizontal", weight=1.1)
    edge("master_to_derived", 683, 486, 683, 509, route="vertical")
    edge("fkv_pass_to_verified", 886, 443, 934, 443, route="horizontal", color="#4F8A45", weight=1.2)
    edge("fkv_fail_loop", 886, 534, 486, 548, route="orthogonal", points=[[1008, 534], [1008, 572], [487, 572], [487, 550]],
         color="#B85A4A", weight=0.9, dash="dash", kind="dashed_feedback_path")

    # DRT-FKV evidence chain.
    container("detectability_panel", 20, 621, 235, 121, fill="#FFFDFC", line="#222222", cid="evidence_chain_region", z=9, rounding=0.055)
    text("detectability_title", 57, 624, 160, 24, "D - Detectability", size=9, weight="bold", cid="detectability_panel")
    text("detectability_question", 39, 646, 197, 22, "Is leakage statistically detectable?", size=6.7, cid="detectability_panel")
    pill("d_snr", 28, 669, 100, 18, "SNR", cid="detectability_panel")
    pill("d_welch", 137, 669, 101, 18, "Welch |t|", cid="detectability_panel")
    pill("d_corr", 28, 690, 121, 18, "1st / 2nd-order correlation", size=5.4, cid="detectability_panel")
    pill("d_poi", 157, 690, 81, 18, "POI consistency", size=5.5, cid="detectability_panel")
    rounded("d_footer", 28, 712, 210, 23, "Statistical leakage evidence only", fill="#E5E3E8", line="none", size=6.2, weight="bold", cid="detectability_panel")
    rounded("detect_to_recover", 278, 664, 78, 32, "Detectability\n↔ Recoverability", fill="#F8E4DA", line="#B97D6E", size=5.6, cid="evidence_chain_region")

    container("recoverability_panel", 375, 621, 271, 121, fill="#FFFDFC", line="#222222", cid="evidence_chain_region", z=9, rounding=0.055)
    text("recoverability_title", 431, 624, 161, 24, "R - Recoverability", size=9, weight="bold", cid="recoverability_panel")
    text("recoverability_question", 393, 646, 235, 27, "Can a usable key be recovered in a fixed-key\nor same-distribution setting?", size=6.4, cid="recoverability_panel")
    pill("r_rank", 384, 671, 60, 18, "Rank", cid="recoverability_panel")
    pill("r_ge", 450, 671, 67, 18, "GE / NTGE", cid="recoverability_panel")
    pill("r_budget", 522, 671, 115, 18, "Minimum trace budget", size=5.4, cid="recoverability_panel")
    pill("r_rounds", 384, 691, 84, 18, "R0-R3 recovered", fill="#E6F0DF", size=5.3, cid="recoverability_panel")
    pill("r_22", 471, 691, 91, 18, "22 / 22 round keys", fill="#E6F0DF", size=5.3, cid="recoverability_panel")
    pill("r_success", 565, 691, 72, 18, "Full-key success", fill="#D5EBCB", size=5.2, cid="recoverability_panel")
    rounded("r_footer", 384, 712, 253, 23, "Requires FKV pass", fill="#E5E3E8", line="none", size=6.2, weight="bold", cid="recoverability_panel")
    rounded("recover_to_transfer", 660, 664, 96, 32, "Fixed-key recovery\n↔ Cross-key transfer", fill="#F8E4DA", line="#B97D6E", size=5.3, cid="evidence_chain_region")

    container("transferability_panel", 769, 621, 235, 121, fill="#FFFDFC", line="#222222", cid="evidence_chain_region", z=9, rounding=0.055)
    text("transferability_title", 807, 624, 160, 24, "T - Transferability", size=9, weight="bold", cid="transferability_panel")
    text("transferability_question", 780, 646, 213, 22, "Does recovery generalize to unseen keys?", size=6.4, cid="transferability_panel")
    pill("t_random", 778, 669, 107, 18, "Random-key tests", cid="transferability_panel")
    pill("t_leaveout", 891, 669, 104, 18, "Leave-one-key-out", cid="transferability_panel")
    pill("t_unseen", 778, 690, 108, 18, "Unseen-key recovery", size=5.4, cid="transferability_panel")
    pill("t_cross", 891, 690, 104, 18, "Cross-key full-key success", fill="#D5EBCB", size=4.9, cid="transferability_panel")
    rounded("t_footer", 778, 712, 217, 23, "Requires unseen-key FKV pass", fill="#E5E3E8", line="none", size=6.1, weight="bold", cid="transferability_panel")
    pill("fkv_validation_bar", 553, 739, 255, 19, "FKV: held-out plaintext/ciphertext validation", size=5.8, cid="evidence_chain_region")

    edge("d_to_bridge", 255, 680, 278, 680, route="horizontal")
    edge("bridge_to_r", 356, 680, 375, 680, route="horizontal")
    edge("r_to_transfer_bridge", 646, 680, 660, 680, route="horizontal")
    edge("transfer_bridge_to_t", 756, 680, 769, 680, route="horizontal")
    edge("fkv_bar_to_transfer", 808, 748, 889, 742, route="orthogonal", points=[[889, 748], [889, 742]])

    region_plan = [
        {"id": "attack_protocol_region", "role": "attack_protocol_and_target_construction", "source_bbox_px": sb(10, 35, 358, 324)},
        {"id": "scoring_engines_region", "role": "local_candidate_scoring_engines", "source_bbox_px": sb(409, 35, 605, 324)},
        {"id": "full_key_recovery_region", "role": "unified_full_key_recovery_and_fkv", "source_bbox_px": sb(10, 367, 1004, 201)},
        {"id": "evidence_chain_region", "role": "detectability_recoverability_transferability_evidence_chain", "source_bbox_px": sb(10, 576, 1004, 188)},
    ]
    return {
        "version": "0.1",
        "metadata": {
            "title": display_title,
            "created_by": "fig4visio.image_auto_scene.full_key_recovery_drt_fkv_evidence_chain",
            "style_profile": "paper_white",
            "fidelity": "semantic_editable_rebuild",
            "architecture_template": "full_key_recovery_drt_fkv_evidence_chain",
            "source_image": str(image_path.resolve()),
            "ocr_items": len(ocr_items),
            "region_strategy": "region_first",
            "visual_reference_layer": False,
            "raster_tile_policy": "semantic_template_no_raster_tiles",
            "partial_raster_tiles": 0,
            "source_visual_inventory": {
                "analysis_basis": "ocr_keyword_triggered_full_key_recovery_drt_fkv_evidence_chain_template",
                "diagram_family": "full_key_recovery_candidate_scoring_fkv_evidence_chain",
                "language_profile": "English technical framework figure",
                "do_not_translate": True,
                "unknown_text_policy": "preserve_visible_ocr_labels_mark_unreadable_do_not_invent",
                "regions": [
                    {"id": "attack_protocol_region", "required_visible_labels": ["Attack Protocol & Target Construction", "SPECK-32/64 Implementations", "Power traces X(t)", "Round-state reconstruction", "Eight target bytes"]},
                    {"id": "scoring_engines_region", "required_visible_labels": ["Local Candidate-Scoring Engines", "IS/MPOI-CPA", "Second-order CPA", "SCP-DL-SCA", "Unified byte-candidate scores"]},
                    {"id": "full_key_recovery_region", "required_visible_labels": ["Unified Full-Key Recovery + FKV", "Candidate fusion / bounded search", "Inverse key schedule", "Full-Key Verification", "Verified 64-bit Master Key"]},
                    {"id": "evidence_chain_region", "required_visible_labels": ["DRT-FKV Evidence Chain", "Detectability", "Recoverability", "Transferability"]},
                ],
            },
            "region_plan": region_plan,
            "notes": [
                "Editable semantic reconstruction for vertically layered full-key recovery and DRT-FKV evidence-chain figures.",
                "Attack protocol, three scoring engines, byte-candidate aggregation, bounded search, inverse key schedule, held-out FKV, pass/fail logic, and D/R/T evidence modules are editable Visio objects.",
                "No original image, local raster tile, or image reference layer is embedded.",
            ],
        },
        "page": {"width": width, "height": height, "units": "px", "origin": "top-left", "target_width_in": TARGET_WIDTH_IN, "background": "#FFFFFF"},
        "nodes": nodes,
        "edges": edges,
        "assets": [],
    }




