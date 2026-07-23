from __future__ import annotations

from pathlib import Path
from typing import Any


TARGET_WIDTH_IN = 13.333


def build_snn_noc_graph_attention_utility_scene(
    image_path: Path,
    width: int,
    height: int,
    ocr_items: list[dict[str, Any]],
    *,
    title: str | None = None,
) -> dict[str, Any]:
    bw, bh = 1433.0, 1075.0
    sx = lambda value: value * width / bw
    sy = lambda value: value * height / bh
    sb = lambda x, y, w, h: [
        round(sx(x), 2),
        round(sy(y), 2),
        round(sx(x + w), 2),
        round(sy(y + h), 2),
    ]
    canonical_title = "SNN/NoC Graph-Attention Utility Learning Architecture"
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    arrow_plan: list[dict[str, Any]] = []
    arrow_index = 0

    serif_fonts = ["Times New Roman", "Cambria", "SimSun", "Microsoft YaHei UI", "Arial"]
    math_fonts = ["Cambria Math", "Times New Roman", "Cambria", "SimSun"]
    cjk_fonts = ["SimSun", "Microsoft YaHei UI", "Times New Roman", "Arial"]

    def node(
        node_id: str,
        kind: str,
        x: float,
        y: float,
        w: float,
        h: float,
        text: str = "",
        *,
        fill: str = "#FFFFFF",
        line: str = "#111111",
        size: float = 9.0,
        weight: str = "regular",
        z: int = 35,
        container_id: str | None = None,
        rounding: float = 0.0,
        align: int = 1,
        role: str = "paper_serif",
        italic: bool = False,
        line_weight: float = 1.0,
        dash: str = "solid",
        color: str = "#111111",
        **extra: Any,
    ) -> dict[str, Any]:
        fonts = math_fonts if role == "math" else (cjk_fonts if role.startswith("cjk") else serif_fonts)
        item: dict[str, Any] = {
            "id": node_id,
            "type": kind,
            "x": round(sx(x), 3),
            "y": round(sy(y), 3),
            "w": round(sx(w), 3),
            "h": round(sy(h), 3),
            "z": z,
            "text": text,
            "source_bbox_px": sb(x, y, w, h),
            "allow_overlap": True,
            "style": {
                "fill": fill,
                "line": line,
                "line_weight_pt": line_weight,
                "line_dash": dash,
                "text_color": color,
                "font_family_candidates": fonts,
                "font_role": role,
                "font_size_pt": size,
                "font_weight": weight,
                "font_italic": italic,
                "text_fit": "shrink_to_fit",
                "min_font_size_pt": 4.0,
                "text_margin_in": 0.012,
                "rounding_in": rounding,
                "text_align": align,
                "vertical_align": 1,
            },
        }
        if container_id:
            item["container_id"] = container_id
        item.update(extra)
        nodes.append(item)
        return item

    def container(
        node_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        *,
        fill: str,
        line: str = "none",
        parent: str | None = None,
        z: int = 3,
        rounding: float = 0.10,
        line_weight: float = 1.0,
    ) -> dict[str, Any]:
        return node(
            node_id,
            "group_container",
            x,
            y,
            w,
            h,
            fill=fill,
            line=line,
            size=1,
            z=z,
            container_id=parent,
            rounding=rounding,
            line_weight=line_weight,
        )

    def label(
        node_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        value: str,
        *,
        size: float = 10.0,
        weight: str = "regular",
        parent: str | None = None,
        align: int = 1,
        role: str = "paper_serif",
        italic: bool = False,
        z: int = 88,
    ) -> dict[str, Any]:
        item = node(
            node_id,
            "text_block",
            x,
            y,
            w,
            h,
            value,
            fill="none",
            line="none",
            size=size,
            weight=weight,
            z=z,
            container_id=parent,
            rounding=0.0,
            align=align,
            role=role,
            italic=italic,
        )
        item["style"]["text_margin_in"] = 0.0
        return item

    def math_label(
        node_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        value: str,
        *,
        size: float = 10.0,
        weight: str = "regular",
        parent: str | None = None,
        z: int = 90,
    ) -> dict[str, Any]:
        item = node(
            node_id,
            "math_text",
            x,
            y,
            w,
            h,
            value,
            fill="none",
            line="none",
            size=size,
            weight=weight,
            z=z,
            container_id=parent,
            role="math",
            italic=True,
        )
        item["math_render_mode"] = "fragments"
        item["style"].update({"math_render_mode": "fragments", "text_margin_in": 0.0})
        return item

    def box(
        node_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        value: str = "",
        *,
        fill: str = "#FFFFFF",
        line: str = "#111111",
        size: float = 9.0,
        weight: str = "regular",
        parent: str | None = None,
        rounding: float = 0.0,
        role: str = "paper_serif",
        z: int = 35,
        line_weight: float = 1.0,
    ) -> dict[str, Any]:
        kind = "rounded_process" if rounding > 0 else "process_box"
        return node(
            node_id,
            kind,
            x,
            y,
            w,
            h,
            value,
            fill=fill,
            line=line,
            size=size,
            weight=weight,
            z=z,
            container_id=parent,
            rounding=rounding,
            role=role,
            line_weight=line_weight,
        )

    def ellipse(
        node_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        value: str,
        *,
        fill: str = "#F9F9F9",
        parent: str | None = None,
        size: float = 12.0,
        italic: bool = False,
        z: int = 47,
    ) -> dict[str, Any]:
        return node(
            node_id,
            "ellipse_node",
            x,
            y,
            w,
            h,
            value,
            fill=fill,
            line="#111111",
            size=size,
            z=z,
            container_id=parent,
            role="math" if italic else "paper_serif",
            italic=italic,
            line_weight=1.2,
        )

    def vector(
        node_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        count: int,
        fill: str,
        *,
        parent: str | None = None,
        z: int = 45,
    ) -> dict[str, Any]:
        item = node(
            node_id,
            "feature_vector_stack",
            x,
            y,
            w,
            h,
            fill="none",
            line="none",
            size=4,
            z=z,
            container_id=parent,
        )
        item.update(
            {
                "orientation": "horizontal",
                "count": count,
                "entries": [""] * count,
                "cell_fills": [fill] * count,
                "cell_gap_in": 0.0,
            }
        )
        item["style"].update(
            {
                "cell_fill": fill,
                "cell_line": "#111111",
                "cell_line_weight_pt": 0.8,
                "cell_rounding_in": 0.0,
                "cell_text_margin_in": 0.0,
            }
        )
        return item

    def edge(
        edge_id: str,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        *,
        from_visual: str,
        to_visual: str,
        route: str = "straight",
        points: list[list[float]] | None = None,
        end_arrow: bool = True,
        begin_arrow: bool = False,
        dash: str = "solid",
        weight: float = 1.15,
        color: str = "#111111",
        intent: str = "data_flow",
        certainty: str = "high",
        z: int = 68,
    ) -> dict[str, Any]:
        nonlocal arrow_index
        arrow_index += 1
        plan_id = f"A{arrow_index:03d}"
        diagonal = route in {"diagonal", "short_diagonal"}
        if route == "smooth_curve":
            kind = "curved_arrow"
        elif route in {"horizontal", "vertical"} and (end_arrow or begin_arrow):
            kind = "lane_arrow"
        elif not end_arrow and not begin_arrow:
            kind = "line_segment"
        else:
            kind = "arrow_connector"
        item: dict[str, Any] = {
            "id": edge_id,
            "type": kind,
            "from_point": [round(sx(x1), 3), round(sy(y1), 3)],
            "to_point": [round(sx(x2), 3), round(sy(y2), 3)],
            "route": "straight" if diagonal or route == "smooth_curve" else route,
            "z": z,
            "arrow_plan_id": plan_id,
            "allow_cross_container": True,
            "allow_direct_cross_container": True,
            "style": {
                "line": color,
                "line_weight_pt": weight,
                "line_dash": dash,
                "begin_arrow": "triangle" if begin_arrow else "none",
                "end_arrow": "triangle" if end_arrow else "none",
                "arrow_size": "small",
            },
        }
        route_points = points or [[x1, y1], [x2, y2]]
        if points:
            item["points"] = [[round(sx(px), 3), round(sy(py), 3)] for px, py in points]
            if route == "orthogonal":
                item["orthogonalize_points"] = True
        if diagonal:
            item["allow_diagonal"] = True
        if route == "smooth_curve":
            item["curve_mode"] = "smooth"
        edges.append(item)

        xs = [point[0] for point in route_points]
        ys = [point[1] for point in route_points]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        bbox = sb(min_x - 1, min_y - 1, max(2.0, max_x - min_x + 2), max(2.0, max_y - min_y + 2))
        if begin_arrow and end_arrow:
            direction = "bidirectional"
            arrowhead = "both"
        elif not begin_arrow and not end_arrow:
            direction = "none"
            arrowhead = "none"
        elif abs(x2 - x1) >= abs(y2 - y1):
            direction = "left_to_right" if x2 >= x1 else "right_to_left"
            arrowhead = "end"
        else:
            direction = "top_to_bottom" if y2 >= y1 else "bottom_to_top"
            arrowhead = "end"
        route_shape = {
            "horizontal": "straight_horizontal",
            "vertical": "straight_vertical",
            "orthogonal": "orthogonal",
            "diagonal": "diagonal",
            "short_diagonal": "short_diagonal",
            "smooth_curve": "smooth_curve",
        }.get(route, "straight")
        arrow_plan.append(
            {
                "id": plan_id,
                "edge_id": edge_id,
                "from": from_visual,
                "to": to_visual,
                "from_visual_object": from_visual,
                "from_anchor_description": f"source-visible boundary near ({x1:.0f}, {y1:.0f})",
                "to_visual_object": to_visual,
                "to_anchor_description": f"source-visible boundary near ({x2:.0f}, {y2:.0f})",
                "route_shape": route_shape,
                "line_style": dash,
                "arrowhead": arrowhead,
                "semantic_intent": intent,
                "source_bbox_px": bbox,
                "must_not_cross": ["unrelated module labels"],
                "relative_position_facts": "Route follows the source-visible lane and preserves its local entry side.",
                "direction": direction,
                "endpoint_boundary_facts": "Endpoints terminate at the visible object boundaries rather than text centers.",
                "certainty": certainty,
            }
        )
        return item

    # Page and source-visible region frames.
    node("page_background", "page_background", 0, 0, bw, bh, fill="#FFFFFF", line="none", z=0, size=1)
    container("main_system_frame", 14, 13, 1405, 864, fill="#FFF0DF", line="#C77924", z=1, rounding=0.12, line_weight=2.0)
    container("output_band", 14, 887, 1405, 176, fill="#D9CFEE", line="none", z=2, rounding=0.08)

    aqua = "#A9E2E0"
    lavender = "#D8CEED"
    pink = "#F3BDC3"
    yellow = "#FFF3AA"
    container("snn_module", 34, 32, 695, 264, fill=aqua, parent="main_system_frame", z=3, rounding=0.10)
    container("noc_module", 34, 311, 695, 272, fill="#91D5D2", parent="main_system_frame", z=3, rounding=0.10)
    container("edge_net_module", 767, 32, 632, 168, fill=lavender, parent="main_system_frame", z=3, rounding=0.10)
    container("graph_attention_module", 769, 218, 631, 258, fill=lavender, parent="main_system_frame", z=3, rounding=0.10)
    container("state_encoder_module", 34, 605, 687, 253, fill=lavender, parent="main_system_frame", z=3, rounding=0.10)
    box("state_notch_mask", 34, 605, 335, 42, fill="#FFF0DF", line="none", parent="main_system_frame", z=6)
    container("stcg_module", 737, 590, 292, 268, fill=yellow, parent="main_system_frame", z=3, rounding=0.10)
    container("message_aggregation_module", 1055, 493, 345, 229, fill=pink, parent="main_system_frame", z=3, rounding=0.10)
    container("state_update_module", 1055, 738, 346, 92, fill=pink, parent="main_system_frame", z=3, rounding=0.10)

    # SNN/SNM graph and node utility table.
    label("snn_title", 49, 42, 620, 38, "Spiking Neuron & Synapse Modules (SNN/SNM)", size=15.5, weight="bold", parent="snn_module", align=0)
    container("snn_graph", 61, 82, 299, 192, fill="none", parent="snn_module", z=8, rounding=0.0)
    ellipse("snn_i", 96, 92, 58, 57, "i", parent="snn_graph", size=16, italic=True)
    ellipse("snn_j", 242, 92, 58, 57, "j", parent="snn_graph", size=16, italic=True)
    ellipse("snn_k", 96, 221, 58, 57, "k", parent="snn_graph", size=16, italic=True)
    ellipse("snn_l", 242, 221, 58, 57, "l", parent="snn_graph", size=16, italic=True)
    label("spike_left", 49, 170, 60, 32, "Spike", size=12.5, parent="snn_graph")
    label("spike_top", 146, 126, 78, 24, "Spike", size=12.5, parent="snn_graph")
    label("synaptic_weight", 282, 159, 92, 66, "Synaptic\nWeight", size=12.5, parent="snn_graph", align=0)

    edge("snn_i_to_j", 154, 108, 242, 108, from_visual="neuron i", to_visual="neuron j", route="horizontal")
    edge("snn_j_to_i", 242, 124, 154, 124, from_visual="neuron j", to_visual="neuron i", route="horizontal")
    edge("snn_i_to_k", 125, 149, 125, 221, from_visual="neuron i", to_visual="neuron k", route="vertical")
    edge("snn_k_to_l", 154, 249, 242, 249, from_visual="neuron k", to_visual="neuron l", route="horizontal")
    edge("snn_i_to_l", 145, 140, 247, 225, from_visual="neuron i", to_visual="neuron l", route="diagonal")
    edge("snn_j_to_k", 249, 140, 145, 226, from_visual="neuron j", to_visual="neuron k", route="diagonal")
    edge("snn_j_to_l", 272, 149, 272, 221, from_visual="neuron j", to_visual="neuron l", route="vertical")
    edge("snn_l_to_j", 257, 221, 257, 149, from_visual="neuron l", to_visual="neuron j", route="vertical")

    container("node_utility_table", 396, 87, 266, 191, fill="#FFFFFF", line="#111111", parent="snn_module", z=9, rounding=0.0, line_weight=1.0)
    box("node_table_header", 397, 88, 264, 57, "节点效用表\n(Node Utility Table)", fill="#3EA7A7", size=10.8, weight="bold", parent="node_utility_table", role="cjk_serif")
    node_rows = [
        ("cpu", "CPU使用率", "1", [18, 18]),
        ("memory", "内存占用", "2", [7, 14, 25, 8]),
        ("network", "网络接口", "3", [25, 15, 9]),
        ("power", "功耗", "0", [7, 13, 20, 27]),
    ]
    for row_index, (prefix, row_label, value, heights) in enumerate(node_rows):
        row_y = 145 + row_index * 33
        box(f"node_{prefix}_label", 397, row_y, 123, 33, row_label, size=10.2, parent="node_utility_table", role="cjk_serif")
        box(f"node_{prefix}_value", 520, row_y, 53, 33, value, size=10.2, parent="node_utility_table")
        container(f"node_{prefix}_chart", 573, row_y, 88, 33, fill="#F5F5F5", line="#111111", parent="node_utility_table", z=12, rounding=0.0)
        for bar_index, bar_height in enumerate(heights):
            box(
                f"node_{prefix}_bar_{bar_index}",
                585 + bar_index * 13,
                row_y + 28 - bar_height,
                9,
                bar_height,
                fill="#43A7A9",
                line="#245D5F",
                parent=f"node_{prefix}_chart",
                z=43,
            )
        box(f"node_{prefix}_baseline", 582, row_y + 27, 67, 1.5, fill="#555555", line="#555555", parent=f"node_{prefix}_chart", z=42)
    math_label("cg_label", 670, 137, 58, 38, "C_G", size=16, weight="bold", parent="snn_module")

    # NoC physical topology and correlation feature table.
    label("noc_title", 51, 320, 560, 40, "NoC Physical Architecture Features", size=15.5, weight="bold", parent="noc_module", align=0)
    container("noc_mesh_panel", 49, 362, 327, 207, fill="#F8F8F8", line="#111111", parent="noc_module", z=9, rounding=0.0)
    label("noc_mesh_title", 170, 365, 92, 30, "NoC", size=11.5, parent="noc_mesh_panel")
    mesh_nodes = {
        "p_top_left": (103, 391, "P", "process_box"),
        "pe_top_mid": (178, 391, "PE", "process_box"),
        "p_top_right": (254, 391, "P", "process_box"),
        "r_mid_left": (103, 449, "R", "ellipse_node"),
        "r_mid_mid": (178, 449, "R", "ellipse_node"),
        "r_mid_right": (254, 449, "R", "ellipse_node"),
        "p_bottom_left": (103, 507, "P", "process_box"),
        "pe_bottom_mid": (178, 507, "PE", "process_box"),
        "p_bottom_right": (254, 507, "P", "process_box"),
    }
    for node_id, (x, y, value, kind) in mesh_nodes.items():
        if kind == "ellipse_node":
            ellipse(node_id, x, y, 35, 35, value, fill="#E5D8CE", parent="noc_mesh_panel", size=11)
        else:
            box(node_id, x, y, 35, 35, value, fill="#E7DFC6", size=10.5, parent="noc_mesh_panel")
    label("core_left", 52, 441, 45, 66, "处理\n核心", size=10.5, parent="noc_mesh_panel", role="cjk_serif")
    label("core_right", 294, 382, 72, 60, "处理器\n核心", size=9.8, parent="noc_mesh_panel", role="cjk_serif")
    label("router_right", 294, 444, 72, 36, "路由器", size=9.8, parent="noc_mesh_panel", role="cjk_serif")
    label("topology_right", 294, 508, 72, 38, "网络拓扑", size=9.8, parent="noc_mesh_panel", role="cjk_serif")

    for edge_id, x1, y1, x2, y2, src, dst in [
        ("noc_top_l_m", 138, 408, 178, 408, "top-left processor", "top-middle PE"),
        ("noc_top_m_r", 213, 408, 254, 408, "top-middle PE", "top-right processor"),
        ("noc_mid_l_m", 138, 466, 178, 466, "left router", "middle router"),
        ("noc_mid_m_r", 213, 466, 254, 466, "middle router", "right router"),
        ("noc_bottom_l_m", 138, 524, 178, 524, "bottom-left processor", "bottom-middle PE"),
        ("noc_bottom_m_r", 213, 524, 254, 524, "bottom-middle PE", "bottom-right processor"),
    ]:
        edge(edge_id, x1, y1, x2, y2, from_visual=src, to_visual=dst, route="horizontal", begin_arrow=True)
    for column, x in enumerate((121, 196, 271)):
        edge(f"noc_v_top_{column}", x, 426, x, 449, from_visual=f"top mesh node {column}", to_visual=f"router {column}", route="vertical", begin_arrow=True)
        edge(f"noc_v_bottom_{column}", x, 484, x, 507, from_visual=f"router {column}", to_visual=f"bottom mesh node {column}", route="vertical", begin_arrow=True)
    diagonal_mesh_edges = [
        ("noc_diag_tl_mm", 136, 421, 181, 452, "top-left processor", "middle router"),
        ("noc_diag_tm_ml", 184, 424, 133, 452, "top-middle PE", "left router"),
        ("noc_diag_tm_mr", 208, 424, 259, 452, "top-middle PE", "right router"),
        ("noc_diag_tr_mm", 257, 422, 210, 452, "top-right processor", "middle router"),
        ("noc_diag_ml_bm", 133, 480, 183, 510, "left router", "bottom-middle PE"),
        ("noc_diag_mm_bl", 183, 480, 134, 510, "middle router", "bottom-left processor"),
        ("noc_diag_mm_br", 209, 480, 259, 510, "middle router", "bottom-right processor"),
        ("noc_diag_mr_bm", 259, 480, 208, 510, "right router", "bottom-middle PE"),
    ]
    for edge_id, x1, y1, x2, y2, src, dst in diagonal_mesh_edges:
        edge(edge_id, x1, y1, x2, y2, from_visual=src, to_visual=dst, route="diagonal", begin_arrow=True, weight=0.9)
    edge(
        "noc_topology_arc",
        108,
        548,
        296,
        548,
        from_visual="NoC topology annotation",
        to_visual="NoC topology label",
        route="straight",
        points=[[108, 548], [132, 556], [165, 561], [202, 563], [239, 561], [271, 556], [296, 548]],
        end_arrow=False,
        dash="dash",
        intent="annotation",
        weight=0.8,
    )

    math_label("ca_label", 389, 399, 62, 40, "C_A", size=16, weight="bold", parent="noc_module")
    edge("noc_to_correlation", 376, 448, 453, 448, from_visual="NoC physical topology", to_visual="correlation feature table", route="horizontal")
    container("correlation_table", 453, 353, 251, 181, fill="#FFFFFF", line="#111111", parent="noc_module", z=9, rounding=0.0)
    box("correlation_header", 454, 354, 249, 61, "关联特征表\n(Correlation Feature Table)", fill="#F39A45", size=10.6, weight="bold", parent="correlation_table", role="cjk_serif")
    correlation_rows = [
        ("connection", "连接类型", "1", "..."),
        ("distance", "距离", "3", "5"),
        ("bandwidth", "带宽", "10", "10"),
        ("latency", "时延", "2", "..."),
    ]
    for row_index, (prefix, row_label, value_a, value_b) in enumerate(correlation_rows):
        row_y = 415 + row_index * 30
        box(f"corr_{prefix}_label", 454, row_y, 109, 30, row_label, fill="#F8B26D", size=10.2, parent="correlation_table", role="cjk_serif")
        box(f"corr_{prefix}_value_a", 563, row_y, 64, 30, value_a, size=10.0, parent="correlation_table")
        box(f"corr_{prefix}_value_b", 627, row_y, 76, 30, value_b, size=10.0, parent="correlation_table")

    # Edge Net and graph-attention/message-passing modules.
    label("edge_net_title", 779, 42, 180, 38, "Edge Net", size=15.5, weight="bold", parent="edge_net_module", align=0)
    box("edge_linear_e", 790, 92, 99, 69, "Linear\n(Wₑ, bₑ)", size=11.2, parent="edge_net_module")
    box("edge_layer_norm", 913, 104, 137, 47, "LayerNorm", size=11.2, parent="edge_net_module")
    box("edge_linear_z", 1068, 92, 96, 69, "Linear\n(W_z, b_z)", size=11.2, parent="edge_net_module")
    box("edge_relu", 1183, 105, 75, 46, "ReLU", size=11.2, parent="edge_net_module")
    box("edge_embedding", 1272, 81, 115, 89, "Edge\nEmbedding\nZₗ→ₖ", size=10.6, weight="bold", parent="edge_net_module")
    edge("cg_to_edge_linear", 662, 181, 790, 126, from_visual="node utility features C_G", to_visual="Edge Net first Linear", route="orthogonal", points=[[662, 181], [742, 181], [742, 126], [790, 126]])
    edge("edge_linear_to_norm", 889, 126, 913, 126, from_visual="Edge Net first Linear", to_visual="LayerNorm", route="horizontal")
    edge("edge_norm_to_linear_z", 1050, 126, 1068, 126, from_visual="LayerNorm", to_visual="Edge Net second Linear", route="horizontal")
    edge("edge_linear_z_to_relu", 1164, 126, 1183, 126, from_visual="Edge Net second Linear", to_visual="ReLU", route="horizontal")
    edge("edge_relu_to_embedding", 1258, 126, 1272, 126, from_visual="ReLU", to_visual="edge embedding", route="horizontal")

    label("graph_attention_title", 786, 228, 270, 40, "Graph Attention", size=15.0, weight="bold", parent="graph_attention_module", align=0)
    box("attention_motifs", 792, 285, 88, 42, "motifs", size=11.0, parent="graph_attention_module")
    box("attention_logits", 917, 272, 95, 69, "Logits\n(qₗₖ)", size=11.0, parent="graph_attention_module")
    box("attention_softmax", 1050, 285, 110, 42, "Softmax", size=11.0, parent="graph_attention_module")
    box("attention_output", 1228, 272, 159, 69, "Attention\nEₗ→ₖ", size=11.0, weight="bold", parent="graph_attention_module")
    label("message_passing_title", 786, 372, 270, 38, "Message Passing", size=15.0, weight="bold", parent="graph_attention_module", align=0)
    box("message_linear", 792, 414, 216, 42, "[Linear (Wₘ, bₘ)]", size=10.8, parent="graph_attention_module")
    box("message_output", 1028, 395, 154, 62, "Message\nMₗ→ₖ", size=11.0, weight="bold", parent="graph_attention_module")
    edge("motifs_to_logits", 880, 306, 917, 306, from_visual="motifs", to_visual="attention logits", route="horizontal")
    edge("logits_to_softmax", 1012, 306, 1050, 306, from_visual="attention logits", to_visual="Softmax", route="horizontal")
    edge("softmax_to_attention", 1160, 306, 1228, 306, from_visual="Softmax", to_visual="attention weights", route="horizontal")
    edge("embedding_to_attention", 1329, 170, 1307, 272, from_visual="edge embedding", to_visual="attention weights", route="orthogonal", points=[[1329, 170], [1329, 203], [1307, 203], [1307, 272]])
    edge("embedding_to_message_linear", 1329, 170, 792, 435, from_visual="edge embedding", to_visual="Message Passing Linear", route="orthogonal", points=[[1329, 170], [1329, 183], [756, 183], [756, 435], [792, 435]])
    edge("correlation_to_message_linear", 704, 435, 792, 435, from_visual="correlation features C_A", to_visual="Message Passing Linear", route="horizontal")
    edge("message_linear_to_message", 1008, 435, 1028, 435, from_visual="Message Passing Linear", to_visual="message embedding", route="horizontal")
    edge("logits_to_message", 964, 341, 1105, 395, from_visual="attention logits", to_visual="message embedding", route="orthogonal", points=[[964, 341], [964, 357], [1105, 357], [1105, 395]])

    # State encoder, temporal token rows, and STCG.
    label("pairwise_label", 74, 596, 90, 37, "Pairwise", size=12.0, parent="main_system_frame")
    math_label("rij_label", 174, 596, 68, 42, "r_ij", size=15, weight="bold", parent="main_system_frame")
    edge("noc_pairwise_to_encoder", 175, 570, 175, 647, from_visual="NoC pairwise relation", to_visual="State Encoder", route="vertical")
    label("global_state_label", 414, 548, 330, 44, "全局映射状态: hₜ", size=14.0, weight="bold", parent="main_system_frame", align=0, role="cjk_serif")
    edge("global_state_to_update", 625, 571, 1055, 783, from_visual="global mapping state h_t", to_visual="state update LayerNorm", route="orthogonal", points=[[625, 571], [1039, 571], [1039, 783], [1055, 783]])
    label("state_encoder_title", 82, 717, 190, 78, "State Encoder\n(MLP-based)", size=14.0, weight="bold", parent="state_encoder_module")
    node("state_fanout", "junction_point", 283, 753, 5, 5, fill="#111111", line="#111111", size=1, z=70, container_id="state_encoder_module")
    label("token_header", 490, 610, 60, 28, "Token", size=10.4, parent="state_encoder_module")
    label("time_header", 556, 610, 60, 28, "Time", size=10.4, parent="state_encoder_module")
    label("source_header", 626, 610, 74, 28, "Source", size=10.4, parent="state_encoder_module")
    token_rows = [
        ("emit", "T_emit", 646, "#9EDFD9", False),
        ("rep", "T_rep", 699, "#78C9C4", True),
        ("burst", "T_burst", 754, "#FFF2A8", True),
        ("route", "T_route", 809, "#F5AAA9", True),
    ]
    for row_index, (prefix, formula, row_y, fill, stacked) in enumerate(token_rows):
        math_label(f"{prefix}_label", 407, row_y - 8, 82, 43, formula, size=14.0, weight="bold", parent="state_encoder_module")
        if stacked:
            box(f"{prefix}_back_2", 497, row_y - 6, 207, 33, fill=fill, line="#333333", parent="state_encoder_module", z=36)
            box(f"{prefix}_back_1", 493, row_y - 3, 207, 33, fill=fill, line="#333333", parent="state_encoder_module", z=38)
        vector(f"{prefix}_tokens", 490, row_y, 211, 32, 10, fill, parent="state_encoder_module", z=44)
        fan_y = row_y + 16
        edge(
            f"state_fan_to_{prefix}",
            286,
            755,
            407,
            fan_y,
            from_visual="State Encoder fan-out",
            to_visual=formula,
            route="diagonal",
            intent="data_flow",
        )

    label("stcg_title", 747, 598, 270, 67, "Spike-to-Packet Traffic\nConflict Graph (STCG)", size=13.0, weight="bold", parent="stcg_module")
    ellipse("stcg_1", 786, 674, 44, 44, "1", parent="stcg_module", size=12)
    ellipse("stcg_2", 930, 674, 44, 44, "2", parent="stcg_module", size=12)
    ellipse("stcg_3", 786, 789, 44, 44, "3", parent="stcg_module", size=12)
    ellipse("stcg_4", 930, 789, 44, 44, "4", parent="stcg_module", size=12)
    label("stcg_hotspot", 834, 655, 96, 46, '"injection\nhotspot"', size=9.0, parent="stcg_module")
    box("stcg_temporal_box", 835, 711, 100, 54, '"temporal\ncontention"', size=8.7, parent="stcg_module", rounding=0.03)
    label("stcg_bottom_contention", 835, 817, 118, 35, '"temporal\ncontention"', size=8.6, parent="stcg_module")
    edge("stcg_1_to_2", 830, 696, 930, 696, from_visual="STCG node 1", to_visual="STCG node 2", route="horizontal")
    edge("stcg_1_to_3", 808, 718, 808, 789, from_visual="STCG node 1", to_visual="STCG node 3", route="vertical")
    edge("stcg_4_to_2", 952, 789, 952, 718, from_visual="STCG node 4", to_visual="STCG node 2", route="vertical")
    edge("stcg_4_to_3", 930, 811, 830, 811, from_visual="STCG node 4", to_visual="STCG node 3", route="horizontal")
    # The source draws 2 -> 3 as a direct diagonal hidden behind the temporal-contention callout.
    edge(
        "stcg_2_to_3_upper",
        934,
        711,
        916,
        728,
        from_visual="STCG node 2",
        to_visual="temporal contention callout boundary",
        route="short_diagonal",
        end_arrow=False,
        z=32,
    )
    edge(
        "stcg_2_to_3_lower",
        849,
        773,
        829,
        794,
        from_visual="temporal contention callout boundary",
        to_visual="STCG node 3",
        route="short_diagonal",
        z=32,
    )

    # Message aggregation and recurrent state update.
    label("aggregation_title", 1096, 503, 276, 39, "Message Aggregation", size=15.0, weight="bold", parent="message_aggregation_module")
    box("aggregation_formula_frame", 1109, 551, 196, 62, parent="message_aggregation_module")
    math_label("aggregation_formula", 1115, 559, 184, 46, "∑ Eₗ→ₖ · Mₗ→ₖ", size=16.0, weight="bold", parent="message_aggregation_module")
    box("aggregation_explanation", 1201, 628, 188, 81, "M = aggregation of\nattention-weighted\nmessages", size=8.8, weight="bold", parent="message_aggregation_module", rounding=0.04, fill="#F7F7F7")
    edge("message_to_aggregation", 1104, 457, 1157, 493, from_visual="message embedding", to_visual="message aggregation", route="diagonal")
    edge("attention_to_aggregation", 1307, 341, 1258, 493, from_visual="attention weights", to_visual="message aggregation", route="diagonal")
    edge("aggregation_to_update", 1190, 613, 1190, 738, from_visual="aggregated message M", to_visual="state update LayerNorm", route="vertical")
    box("state_update_frame", 1072, 754, 311, 60, parent="state_update_module")
    math_label("state_update_formula", 1080, 764, 295, 40, "Tₖ = LayerNorm(Tₖ + M)", size=13.0, weight="bold", parent="state_update_module")

    # Output heads, objective, optimizer, and update equation.
    label("output_title", 138, 891, 130, 37, "Output", size=14.0, weight="bold", parent="output_band")
    label("output_values", 80, 925, 244, 114, "Updated Tₖ\nEdge Embedding Z\nAttention E\nGlobal hₜ", size=13.2, parent="output_band", align=0)
    edge("output_bracket_left", 69, 919, 69, 1046, from_visual="output list left bracket", to_visual="output list left bracket", route="vertical", end_arrow=False, intent="annotation", weight=1.4)
    edge("output_bracket_left_top", 69, 919, 82, 919, from_visual="output list left bracket", to_visual="output list", route="horizontal", end_arrow=False, intent="annotation", weight=1.4)
    edge("output_bracket_left_bottom", 69, 1046, 82, 1046, from_visual="output list left bracket", to_visual="output list", route="horizontal", end_arrow=False, intent="annotation", weight=1.4)
    edge("output_bracket_right", 328, 919, 328, 1046, from_visual="output list right bracket", to_visual="output list right bracket", route="vertical", end_arrow=False, intent="annotation", weight=1.4)
    edge("output_bracket_right_top", 315, 919, 328, 919, from_visual="output list", to_visual="output list right bracket", route="horizontal", end_arrow=False, intent="annotation", weight=1.4)
    edge("output_bracket_right_bottom", 315, 1046, 328, 1046, from_visual="output list", to_visual="output list right bracket", route="horizontal", end_arrow=False, intent="annotation", weight=1.4)
    box("node_utility_head", 451, 903, 230, 68, "Node Utility", fill="#9DDEDA", size=14.0, parent="output_band", rounding=0.05)
    box("edge_utility_head", 451, 984, 230, 68, "Edge Utility", fill="#F2AEB2", size=14.0, parent="output_band", rounding=0.05)
    node("utility_merge", "junction_point", 728, 936, 5, 5, fill="#111111", line="#111111", size=1, z=70, container_id="output_band")
    edge("output_to_node_utility", 345, 936, 451, 936, from_visual="output vector", to_visual="Node Utility head", route="horizontal")
    edge("output_to_edge_utility", 345, 936, 451, 1018, from_visual="output vector", to_visual="Edge Utility head", route="orthogonal", points=[[345, 936], [397, 936], [397, 1018], [451, 1018]])
    edge("node_utility_to_merge", 681, 936, 728, 936, from_visual="Node Utility head", to_visual="utility merge", route="horizontal", end_arrow=False)
    edge("edge_utility_to_merge", 681, 1018, 728, 936, from_visual="Edge Utility head", to_visual="utility merge", route="orthogonal", points=[[681, 1018], [728, 1018], [728, 936]], end_arrow=False)
    box("loss_box", 777, 901, 355, 78, parent="output_band")
    label("loss_title", 900, 902, 110, 30, "Loss", size=13.0, weight="bold", parent="output_band")
    math_label("loss_node_term", 790, 928, 84, 41, "αL_node", size=12.0, parent="output_band")
    math_label("loss_plus_1", 878, 928, 20, 41, "+", size=12.0, parent="output_band")
    math_label("loss_edge_term", 902, 928, 84, 41, "βL_edge", size=12.0, parent="output_band")
    math_label("loss_plus_2", 990, 928, 20, 41, "+", size=12.0, parent="output_band")
    math_label("loss_global_term", 1014, 928, 106, 41, "γL_global", size=12.0, parent="output_band")
    edge("utility_merge_to_objective", 728, 936, 777, 936, from_visual="utility merge", to_visual="Loss", route="horizontal")
    box("optimizer_box", 1190, 901, 208, 79, "Optimizer\n(e.g., SGD/Adam)", size=12.5, parent="output_band")
    box("theta_update_frame", 1133, 1007, 267, 47, parent="output_band")
    math_label("theta_update", 1141, 1013, 251, 35, "θₜ₊₁ = θₜ − η∇Lₗₒₛₛ", size=13.0, parent="output_band")
    edge("state_update_to_optimizer", 1294, 814, 1294, 901, from_visual="updated state T_k", to_visual="Optimizer", route="vertical")
    edge("optimizer_to_objective", 1190, 939, 1132, 939, from_visual="Optimizer", to_visual="Loss", route="horizontal")
    edge("optimizer_to_theta", 1294, 980, 1294, 1007, from_visual="Optimizer", to_visual="parameter update equation", route="vertical")

    base_region_plan = [
        {"id": "snn_module", "role": "spiking_neuron_synapse_and_node_utility", "source_bbox_px": sb(34, 32, 695, 264)},
        {"id": "noc_module", "role": "noc_physical_topology_and_correlation_features", "source_bbox_px": sb(34, 311, 695, 272)},
        {"id": "edge_net_module", "role": "edge_embedding_network", "source_bbox_px": sb(767, 32, 632, 168)},
        {"id": "graph_attention_module", "role": "graph_attention_and_message_passing", "source_bbox_px": sb(769, 218, 631, 258)},
        {"id": "state_encoder_module", "role": "state_encoder_and_temporal_token_rows", "source_bbox_px": sb(34, 605, 687, 253)},
        {"id": "stcg_module", "role": "spike_to_packet_traffic_conflict_graph", "source_bbox_px": sb(737, 590, 292, 268)},
        {"id": "message_aggregation_module", "role": "attention_weighted_message_aggregation", "source_bbox_px": sb(1055, 493, 345, 229)},
        {"id": "state_update_module", "role": "global_state_residual_layernorm_update", "source_bbox_px": sb(1055, 738, 346, 92)},
        {"id": "output_band", "role": "utility_heads_loss_optimizer_and_parameter_update", "source_bbox_px": sb(14, 887, 1405, 176)},
    ]
    region_plan = [
        {
            **region,
            "target_bbox": region["source_bbox_px"],
            "container_id": region["id"],
            "crop_type": "module",
        }
        for region in base_region_plan
    ]
    region_plan.extend(
        [
            {"id": "global_layout", "role": "whole_page_layout", "source_bbox_px": sb(14, 13, 1405, 1050), "target_bbox": sb(14, 13, 1405, 1050), "container_id": "main_system_frame", "crop_type": "global"},
            {"id": "input_left_features", "role": "left_input_feature_sources", "source_bbox_px": sb(34, 32, 695, 551), "target_bbox": sb(34, 32, 695, 551), "crop_type": "input"},
            {"id": "core_attention_message", "role": "central_core_attention_and_aggregation", "source_bbox_px": sb(767, 218, 633, 612), "target_bbox": sb(767, 218, 633, 612), "crop_type": "core"},
            {"id": "arrow_dense_topology", "role": "arrow_dense_topology_and_cross_module_trunks", "source_bbox_px": sb(49, 82, 1351, 748), "target_bbox": sb(49, 82, 1351, 748), "crop_type": "arrow_dense"},
            {"id": "small_text_tables_formulas", "role": "small_text_tables_formulas_and_ports", "source_bbox_px": sb(396, 87, 1004, 370), "target_bbox": sb(396, 87, 1004, 370), "crop_type": "small_text"},
        ]
    )

    def inventory_region(
        region_id: str,
        bbox: list[float],
        labels: list[str],
        motifs: list[str],
        *,
        formulas: list[str] | None = None,
        crop_types: list[str] | None = None,
        edge_motifs: list[str] | None = None,
    ) -> dict[str, Any]:
        return {
            "id": region_id,
            "source_bbox_px": bbox,
            "required_labels": labels,
            "required_formulas": formulas or [],
            "required_component_motifs": motifs,
            "required_edge_motifs": edge_motifs or ["source-visible solid black directed connectors"],
            "required_ports_or_boundaries": ["connectors terminate at visible module or shape boundaries"],
            "required_crop_types": crop_types or ["module"],
            "text_layout_facts": ["Times-like serif typography", "mixed Chinese/English labels preserve source line breaks", "formula labels remain unwrapped"],
            "box_style_facts": ["pastel rounded module container", "white internal boxes use square black outlines", "compact internal padding"],
            "line_style_facts": ["black 1-2 pt solid lines", "small filled triangular arrowheads", "cross-module routes use fixed visible lanes"],
            "shadow_facts": ["no visible drop shadow or glow"],
            "density_facts": ["dense paper-figure layout with narrow but visible gutters"],
        }

    inventory_regions = [
        inventory_region("global_layout", sb(14, 13, 1405, 1050), ["SNN/SNM", "NoC", "Graph Attention", "Output"], ["nine-region page composition"], crop_types=["global"]),
        inventory_region("input_left_features", sb(34, 32, 695, 551), ["Spiking Neuron & Synapse Modules (SNN/SNM)", "NoC Physical Architecture Features"], ["four-neuron directed graph", "3x3 NoC mesh", "two bilingual feature tables"], crop_types=["input"]),
        inventory_region("snn_module", sb(34, 32, 695, 264), ["Spiking Neuron & Synapse Modules (SNN/SNM)", "Spike", "Synaptic Weight", "节点效用表", "Node Utility Table", "C_G"], ["four-neuron directed graph", "bilingual utility table", "mini bar charts"], formulas=["C_G"]),
        inventory_region("noc_module", sb(34, 311, 695, 272), ["NoC Physical Architecture Features", "NoC", "处理核心", "路由器", "网络拓扑", "关联特征表", "Correlation Feature Table", "C_A"], ["3x3 processor-router mesh", "correlation table"], formulas=["C_A"], edge_motifs=["bidirectional mesh links", "diagonal router links", "dashed topology arc"]),
        inventory_region("edge_net_module", sb(767, 32, 632, 168), ["Edge Net", "Linear", "LayerNorm", "ReLU", "Edge Embedding"], ["five-stage horizontal layer sequence"], formulas=["(W_e, b_e)", "(W_z, b_z)", "Z_l→k"]),
        inventory_region("graph_attention_module", sb(769, 218, 631, 258), ["Graph Attention", "motifs", "Logits", "Softmax", "Attention", "Message Passing", "Message"], ["attention scoring lane", "message lane", "shared edge-embedding trunk"], formulas=["q_lk", "E_l→k", "M_l→k"], edge_motifs=["Edge Embedding branches to Attention and Message Passing", "Logits drops into Message"]),
        inventory_region("state_encoder_module", sb(34, 605, 687, 253), ["State Encoder (MLP-based)", "Pairwise r_ij", "Token", "Time", "Source"], ["four-way fan-out", "stacked temporal token rows"], formulas=["T_emit", "T_rep", "T_burst", "T_route"]),
        inventory_region("stcg_module", sb(737, 590, 292, 268), ["Spike-to-Packet Traffic Conflict Graph (STCG)", "injection hotspot", "temporal contention"], ["four-node directed conflict graph"], edge_motifs=["1→2", "1→3", "4→2", "4→3", "2→3"]),
        inventory_region("core_attention_message", sb(767, 218, 633, 612), ["Graph Attention", "Message Aggregation", "LayerNorm"], ["central graph-attention, message aggregation, and state-update core"], formulas=["Σ E_l→k · M_l→k", "T_k = LayerNorm(T_k + M)"], crop_types=["core"]),
        inventory_region("message_aggregation_module", sb(1055, 493, 345, 229), ["Message Aggregation", "attention-weighted messages"], ["weighted aggregation formula and explanation"], formulas=["Σ E_l→k · M_l→k"]),
        inventory_region("state_update_module", sb(1055, 738, 346, 92), ["LayerNorm"], ["residual layer-normalization update"], formulas=["T_k = LayerNorm(T_k + M)"]),
        inventory_region("output_band", sb(14, 887, 1405, 176), ["Output", "Node Utility", "Edge Utility", "Loss", "Optimizer"], ["bracketed outputs", "dual utility heads", "training objective and optimizer"], formulas=["αL_node + βL_edge + γL_global", "θ_t+1 = θ_t − η∇L_loss"], crop_types=["output"]),
        inventory_region("arrow_dense_topology", sb(49, 82, 1351, 748), ["Spike", "C_G", "C_A", "Attention", "Message"], ["SNN graph, NoC mesh, and cross-module routing trunks"], crop_types=["arrow_dense"], edge_motifs=["directed SNN links", "bidirectional NoC mesh", "orthogonal Edge Embedding trunk", "attention/message fan-in"]),
        inventory_region("small_text_tables_formulas", sb(396, 87, 1004, 370), ["Node Utility Table", "Correlation Feature Table", "LayerNorm", "Softmax"], ["small bilingual tables and compact math boxes"], formulas=["C_G", "C_A", "Z_l→k", "E_l→k", "M_l→k"], crop_types=["small_text"]),
    ]

    return {
        "version": "0.1",
        "metadata": {
            "title": canonical_title,
            "created_by": "fig4visio.image_auto_scene.snn_noc_graph_attention_utility_learning",
            "style_profile": "paper_white",
            "fidelity": "semantic_editable_rebuild",
            "architecture_template": "snn_noc_graph_attention_utility_learning",
            "source_image": str(image_path.resolve()),
            "ocr_items": len(ocr_items),
            "region_strategy": "region_first",
            "replica_review_mode": "strict_replica",
            "replica_stage": "detail_polish",
            "visual_reference_layer": False,
            "raster_tile_policy": "semantic_template_no_raster_tiles",
            "partial_raster_tiles": 0,
            "source_visual_inventory": {
                "analysis_basis": "visual_llm_source_image_with_local_crop_review",
                "diagram_family": "snn_noc_graph_attention_utility_learning_architecture",
                "language_profile": "mixed Chinese and English paper-style architecture figure",
                "do_not_translate": True,
                "unknown_text_policy": "mark_unreadable_do_not_invent",
                "scene_authoring_mode": "fresh_scene_authored_from_visual_source_inventory",
                "prior_scene_policy": "do_not_patch_or_reuse_prior_round_scenes",
                "typography": "Times-like paper serif with CJK serif fallback and math-capable formula text",
                "regions": inventory_regions,
            },
            "region_plan": region_plan,
            "arrow_plan": arrow_plan,
            "notes": [
                "Source-driven editable reconstruction of SNN/SNM, NoC topology, state encoding, STCG, graph attention, message aggregation, utility heads, and optimization flow.",
                "Mixed Chinese/English labels, formulas, tables, mini bar charts, mesh nodes, token rows, and every source-visible major connector are editable Visio objects.",
                "No original image, crop, local raster tile, or visual reference layer is embedded.",
            ],
        },
        "page": {
            "width": width,
            "height": height,
            "units": "px",
            "origin": "top-left",
            "target_width_in": TARGET_WIDTH_IN,
            "background": "#FFFFFF",
        },
        "nodes": nodes,
        "edges": edges,
        "assets": [],
    }
