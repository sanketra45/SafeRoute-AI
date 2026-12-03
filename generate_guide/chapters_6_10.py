"""
SafeRoute AI Study Guide - Chapters 6 to 10
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, USABLE_WIDTH, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT,
    p, bullet, num_item, h1, h2, h3, chapter_banner, callout, code_box,
    formula_box, create_table, chapter_summary_section
)

def get_chapters_6_10():
    flowables = []

    # =========================================================================
    # CHAPTER 6: ACCIDENT RISK PREDICTION
    # =========================================================================
    flowables.extend(chapter_banner(6, "Accident Risk Prediction Engine"))

    flowables.append(p(
        "Accident risk prediction in SafeRoute AI is an interactive, multi-variate statistical evaluation that transforms "
        "geographical, temporal, and environmental factors into a discrete safety classification: <b>High</b>, <b>Medium</b>, or <b>Low</b> risk. "
        "Rather than relying on intuitive heuristics, the platform uses the serialized Random Forest classifier (`model.pkl`) served "
        "via Flask's `POST /predict-risk` endpoint."
    ))

    flowables.append(h1("1. The Four Risk Factor Dimensions"))
    flowables.append(p("The predictive model ingests variables spanning four distinct physical dimensions:"))
    flowables.append(bullet("<b>1. Spatial Factors (Location):</b> Latitude and Longitude coordinates snap the inquiry to the geographical grid, capturing spatial proximity to historical high-collision zones."))
    flowables.append(bullet("<b>2. Temporal Factors (Time of Day):</b> The 24-hour hour index determines whether the journey coincides with reduced nighttime visibility (`is_night`: 20:00 to 05:00) or high-volume commuter congestion (`is_peak`: 08:00–10:00, 17:00–20:00)."))
    flowables.append(bullet("<b>3. Structural Factors (Road Infrastructure):</b> Road categorization (`Highway`, `Junction`, `Flyover`, `City Road`) and traffic density (`High`, `Medium`, `Low`) reflect the structural conflict opportunities for vehicles."))
    flowables.append(bullet("<b>4. Environmental Factors (Atmospheric Conditions):</b> Weather states (`Clear`, `Cloudy`, `Rain`, `Fog`, `Haze`) modulate braking distance, pavement adhesion, and driver perception."))

    flowables.append(h1("2. Prediction API Request & Response Lifecycle"))
    flowables.append(p(
        "When an inference request arrives at Flask's `POST /predict-risk`, `ml_service.py:predict()` executes a rigorous multi-step "
        "sanitization and inference pipeline:"
    ))
    flowables.append(code_box(
        "{\n"
        "  \"latitude\": 21.12234,\n"
        "  \"longitude\": 79.09428,\n"
        "  \"time_of_day\": 18,\n"
        "  \"weather\": \"Rain\",\n"
        "  \"road_type\": \"Junction\",\n"
        "  \"traffic_density\": \"High\",\n"
        "  \"accident_count\": 52\n"
        "}",
        language="json"
    ))
    flowables.append(p(
        "<b>Step 1: Default Fallback Handling:</b> If optional parameters are omitted in the JSON payload, the microservice applies defensive defaults: "
        "`accident_count = 5`, `weather = 'Clear'`, `road_type = 'City Road'`, `traffic_density = 'Low'`, and derives the current server hour if omitted.<br/>"
        "<b>Step 2: Safe Label Transformation:</b> Categorical strings are passed through the serialized `LabelEncoder` objects. If an unseen string arrives, "
        "it is safely mapped to the default training class to prevent uncaught runtime exceptions.<br/>"
        "<b>Step 3: Vector Assembly:</b> A single-row Pandas DataFrame is constructed with columns aligned strictly to the training feature order: "
        "`['latitude', 'longitude', 'time_of_day', 'weather_enc', 'road_enc', 'density_enc', 'accident_count', 'is_night', 'is_peak', 'is_bad_weather']`.<br/>"
        "<b>Step 4: Probabilistic Inference (`predict_proba`):</b> Rather than calling `model.predict()`, the service invokes `model.predict_proba()`. "
        "This returns a probability distribution across all three classes (e.g., `[0.85, 0.05, 0.10]` for `[High, Low, Medium]`).<br/>"
        "<b>Step 5: Confidence & Output Formatting:</b> The service extracts the maximum probability as the confidence score, maps the argmax index back "
        "via `le_risk.inverse_transform()`, and dispatches the standardized response:"
    ))
    flowables.append(code_box(
        "{\n"
        "  \"success\": true,\n"
        "  \"riskLevel\": \"HIGH\",\n"
        "  \"confidence\": 0.85,\n"
        "  \"message\": \"High accident risk predicted based on junction location and adverse rain conditions.\",\n"
        "  \"features\": {\n"
        "    \"is_night\": 0,\n"
        "    \"is_peak\": 1,\n"
        "    \"is_bad_weather\": 1\n"
        "  }\n"
        "}",
        language="json"
    ))

    flowables.append(h1("3. Complete Numerical Walkthrough of Prediction Logic"))
    flowables.append(p(
        "To illustrate how an input vector traverses the decision ensemble, consider a query for <b>Chatrapati Square, Nagpur</b> at 18:00 on a rainy evening:"
    ))
    flowables.append(bullet("Input: `lat=21.12234`, `lng=79.09428`, `hour=18`, `weather='Rain'`, `road='Junction'`, `density='High'`, `accidents=52`."))
    flowables.append(bullet("Encoding: `weather_enc = 4` (Rain), `road_enc = 3` (Junction), `density_enc = 0` (High)."))
    flowables.append(bullet("Derived Flags: `is_night = 0` ($18 \\notin [20..5]$), `is_peak = 1` ($18 \\in [17..20]$), `is_bad_weather = 1` ('Rain' $\\in$ ['Rain', 'Fog', 'Haze'])."))
    flowables.append(bullet("Vector: $\\mathbf{x} = [21.12234, 79.09428, 18, 4, 3, 0, 52, 0, 1, 1]$."))
    flowables.append(bullet("Ensemble Evaluation: 85 trees split on `accident_count > 30` and `is_bad_weather == 1` leading to leaf node `High`. 10 trees vote `Medium`, and 5 vote `Low`."))
    flowables.append(bullet("Output: Argmax class is <b>HIGH</b> with a confidence of $\\frac{85}{100} = 85.0\\%$."))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 6 traced the operational pipeline of the Accident Risk Prediction Engine. We examined the four dimensions of road hazard variables, "
        "the JSON interface of the `/predict-risk` endpoint, the defensive fallback mechanisms for missing attributes, and a complete numerical walkthrough "
        "demonstrating soft-voting probabilistic inference.",
        [
            ["predict_proba", "A scikit-learn method returning the array of predicted class probabilities for an input sample."],
            ["Confidence Score", "The maximum class probability output by the ensemble, indicating model certainty."],
            ["Argmax", "The mathematical operation that identifies the index of the highest numerical value in an array."],
            ["Defensive Defaults", "Pre-configured baseline values applied to optional input parameters to ensure robust system operation."],
            ["Feature Vector", "An ordered one-dimensional array of numerical values representing an observation in machine learning."]
        ],
        [
            "The prediction engine combines spatial, temporal, structural, and environmental factors into a 10-feature vector.",
            "Inference utilizes `predict_proba()` to compute both the predicted risk tier and a numerical confidence score.",
            "Missing optional attributes are defensively populated with conservative defaults (`weather='Clear'`, `density='Low'`).",
            "Temporal flags (`is_night`, `is_peak`) and weather flags (`is_bad_weather`) are derived dynamically on the fly."
        ],
        [
            "Why is `predict_proba()` mathematically superior to calling `predict()` directly in a decision-support system?",
            "What potential bias is introduced by defaulting missing `accident_count` to 5 in `ml_service.py`?",
            "Explain how the `inverse_transform` method of `LabelEncoder` translates integer predictions back to human-readable strings.",
            "How does the model handle an incoming HTTP request that provides an hour of 25 (an invalid time)?",
            "What is the operational difference between the risk classification of an individual coordinate and the risk of a multi-segment route?"
        ],
        [
            "What exact HTTP response code does `/predict-risk` return if the model binary `model.pkl` failed to load at startup?",
            "Which Java DTO in `src/main/java/com/saferoute/project/dto/` models the request payload for risk prediction?",
            "Where in `saferoute-ui` is the `predictRisk()` service function defined?",
            "How does `PredictionController.java` in Spring Boot bridge frontend prediction requests to Python Flask?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 7: GRAPH THEORY & CLASSICAL ROUTING ALGORITHMS
    # =========================================================================
    flowables.extend(chapter_banner(7, "Graph Theory & Classical Routing Algorithms"))

    flowables.append(p(
        "At its mathematical foundation, urban road navigation is an application of <b>Graph Theory</b>. Spatial street networks are "
        "naturally modeled as discrete topological graphs. To appreciate the safety innovations of SafeRoute AI, one must first establish "
        "a rigorous understanding of classical pathfinding algorithms."
    ))

    flowables.append(h1("1. Road Networks as Directed Multi-Graphs"))
    flowables.append(p(
        "In SafeRoute AI, the road network of Nagpur is represented as a <b>MultiDiGraph</b> $G = (V, E)$ using NetworkX:"
    ))
    flowables.append(bullet("<b>Vertices / Nodes ($V$):</b> Represent physical roadway intersections, dead ends, or geometric curvature points. Each node possesses geographic attributes: latitude ($y$) and longitude ($x$)."))
    flowables.append(bullet("<b>Directed Edges ($E$):</b> Represent drivable street segments connecting two intersections. Edges are <i>directed</i> to respect one-way restrictions. A 'multi-graph' permits multiple distinct parallel edges between two nodes (e.g., a local service road running parallel to an elevated highway)."))
    flowables.append(bullet("<b>Edge Attributes:</b> Every edge contains crucial metadata extracted from OpenStreetMap: physical length ($L$ in meters), highway functional classification (`motorway`, `primary`, `residential`), speed limit (`maxspeed`), surface type (`asphalt`, `gravel`), illumination (`lit`), and junction status."))

    flowables.append(h1("2. Dijkstra's Algorithm vs. A* Search Algorithm"))
    flowables.append(p(
        "Finding the shortest path between an origin node $s$ and a destination node $t$ is historically solved using two foundational algorithms:"
    ))
    flowables.append(h2("Dijkstra's Algorithm (Exhaustive Uniform-Cost Search)"))
    flowables.append(p(
        "Published by Edsger Dijkstra in 1959, Dijkstra's algorithm maintains a priority queue of unvisited nodes, repeatedly expanding the node with "
        "the smallest accumulated path cost $g(n)$ from the start. While mathematically guaranteed to find the optimal shortest path in graphs with non-negative "
        "edge weights, Dijkstra's search is <b>blind</b>: it expands radially in all directions like a circular ripple on water, wasting massive computational "
        "cycles exploring nodes directed away from the destination."
    ))

    flowables.append(h2("A* Search Algorithm (Heuristic-Guided Search)"))
    flowables.append(p(
        "Formulated by Peter Hart, Nils Nilsson, and Bertram Raphael in 1968, the A* (A-Star) algorithm augments Dijkstra's search by incorporating "
        "a domain-specific <b>heuristic evaluation function</b> $h(n)$:"
    ))
    flowables.append(formula_box(
        "f(n) = g(n) + h(n)",
        "A* Evaluation Function: f(n) = Total estimated path cost through node n; "
        "g(n) = Exact accumulated cost from origin to n; h(n) = Heuristic estimate from n to goal."
    ))
    flowables.append(p(
        "By prioritizing the priority queue using $f(n)$ rather than $g(n)$ alone, A* projects an elliptical search beam directed squarely toward the goal, "
        "pruning thousands of irrelevant nodes and dramatically accelerating path convergence."
    ))

    flowables.append(h1("3. Heuristic Admissibility & The Haversine Distance"))
    flowables.append(p(
        "For the A* algorithm to guarantee finding the mathematically optimal shortest path, the heuristic function $h(n)$ must be <b>admissible</b>. "
        "An admissible heuristic <i>never overestimates</i> the true remaining cost to the goal ($h(n) \\le h^*(n)$ for all $n$, where $h^*(n)$ is true cost)."
    ))
    flowables.append(p(
        "In geospatial navigation, the physical straight-line distance across the Earth's curved spherical surface represents the absolute minimum "
        "possible travel distance between any two coordinates (the Euclidean lower bound). SafeRoute AI computes this using the <b>Haversine Formula</b>:"
    ))
    flowables.append(formula_box(
        "a = \\sin^2\\left(\\frac{\\Delta \\phi}{2}\\right) + \\cos(\\phi_1) \\cos(\\phi_2) \\sin^2\\left(\\frac{\\Delta \\lambda}{2}\\right)\n"
        "d = 2 R \\arcsin\\left(\\sqrt{a}\\right)",
        "Haversine Formula: phi = latitude in radians, lambda = longitude in radians, R = 6,371,000 meters (Earth's mean radius)."
    ))
    flowables.append(p(
        "Because no motorable road can ever be shorter than the straight-line Haversine geodesic distance connecting two coordinates ($L_{\\text{road}} \\ge d_{\\text{haversine}}$), "
        "the Haversine heuristic is strictly admissible, guaranteeing optimal graph convergence."
    ))

    flowables.append(h1("4. Step-by-Step Worked A* Numerical Example"))
    flowables.append(p(
        "Consider navigating a simplified 5-node graph from Start ($S$) to Goal ($G$):"
    ))
    flowables.append(bullet("Nodes: $S, A, B, C, G$. Straight-line heuristic distances to $G$: $h(S)=1000m, h(A)=600m, h(B)=500m, h(C)=300m, h(G)=0m$."))
    flowables.append(bullet("Directed Edges: $(S, A)=400m$, $(S, B)=600m$, $(A, C)=500m$, $(B, C)=200m$, $(C, G)=400m$."))
    flowables.append(p(
        "<b>Iteration 1:</b> Start at $S$. $g(S)=0, f(S)=0 + 1000 = 1000$. Expand neighbors $A$ and $B$:<br/>"
        "• Neighbor $A$: $g(A) = 400$, $f(A) = 400 + 600 = 1000$.<br/>"
        "• Neighbor $B$: $g(B) = 600$, $f(B) = 600 + 500 = 1100$.<br/>"
        "Priority Queue: $[A (1000), B (1100)]$. Pop $A$."
    ))
    flowables.append(p(
        "<b>Iteration 2:</b> From $A$, expand neighbor $C$:<br/>"
        "• $g(C) = 400 + 500 = 900$, $f(C) = 900 + 300 = 1200$.<br/>"
        "Priority Queue: $[B (1100), C (1200)]$. Pop $B$."
    ))
    flowables.append(p(
        "<b>Iteration 3:</b> From $B$, expand neighbor $C$:<br/>"
        "• Alternate path to $C$: $g(C) = 600 + 200 = 800$. Since $800 < 900$, update $C$!<br/>"
        "• Revised $f(C) = 800 + 300 = 1100$.<br/>"
        "Priority Queue: $[C (1100)]$. Pop $C$."
    ))
    flowables.append(p(
        "<b>Iteration 4:</b> From $C$, expand Goal $G$:<br/>"
        "• $g(G) = 800 + 400 = 1200$, $f(G) = 1200 + 0 = 1200$.<br/>"
        "Priority Queue pops $G$. Path finalized: $S \\to B \\to C \\to G$ with optimal distance 1200m!"
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 7 explored the graph-theoretic foundations of geospatial routing. We formulated street networks as directed multi-graphs, contrasted "
        "Dijkstra's uniform-cost search against A*'s heuristic-guided search, proved heuristic admissibility using the Haversine formula, and traced a "
        "complete worked 5-node A* traversal.",
        [
            ["MultiDiGraph", "A directed graph permitting multiple parallel edges between the same origin and destination nodes."],
            ["A* Search", "A best-first graph search algorithm that prioritizes nodes based on f(n) = g(n) + h(n)."],
            ["Heuristic Function", "A mathematical estimate of the remaining distance or cost from a candidate node to the target destination."],
            ["Admissibility", "The property of a heuristic that guarantees it never overestimates the true remaining cost to the goal."],
            ["Haversine Formula", "A spherical trigonometric equation computing the great-circle distance between two GPS coordinates."]
        ],
        [
            "Road segments in OSMnx contain rich physical attributes: length, maxspeed, lighting, surface, and junction geometry.",
            "Dijkstra searches blindly in all directions; A* uses a heuristic to guide the search frontier directly toward the goal.",
            "Straight-line Haversine distance is strictly admissible because roads can never be shorter than direct physical Euclidean distance.",
            "NetworkX provides high-performance C-optimized implementations of `astar_path()` over Python graph objects."
        ],
        [
            "Why is Dijkstra's algorithm computationally inefficient for large metropolitan road networks compared to A*?",
            "What mathematical failure occurs in A* if the heuristic function $h(n)$ is inadmissible (overestimates cost)?",
            "Explain why the curvature of the Earth makes Euclidean distance ($d = \\sqrt{\\Delta x^2 + \\Delta y^2}$) inaccurate for large distances.",
            "What is the time complexity of the A* algorithm in the worst case versus average case?",
            "How does NetworkX handle multi-edges when evaluating candidate routes between two adjacent intersections?"
        ],
        [
            "Which NetworkX function is invoked in `risk_router.py` to calculate pathfinding trajectories?",
            "What value for Earth's radius $R$ in meters is hardcoded in `_haversine_m()` in `risk_router.py`?",
            "How does `_nearest_node()` in `risk_router.py` snap floating-point GPS coordinates to discrete graph vertices?",
            "What occurs if origin and destination snap to the exact same graph vertex?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 8: SAFETY-WEIGHTED A* ALGORITHM & DYNAMIC COST MODEL
    # =========================================================================
    flowables.extend(chapter_banner(8, "Safety-Weighted A* Algorithm & Dynamic Cost Model"))

    flowables.append(p(
        "The central algorithmic breakthrough of SafeRoute AI is the <b>Safety-Weighted A* Algorithm</b> implemented in `MlService/risk_router.py` "
        "and `tile_router.py`. While classical A* minimizes physical meters, SafeRoute AI reformulates edge traversal costs to incorporate multi-factor "
        "infrastructural risk and accident blackspot proximity."
    ))

    flowables.append(h1("1. Why the Shortest Route is Not the Safest Route"))
    flowables.append(p(
        "In conventional navigation, if Route A traverses an unlit, 8-lane major arterial intersecting a known fatality blackspot and measures 1,000 meters, "
        "while Route B uses well-lit, median-separated residential avenues measuring 1,150 meters, standard algorithms will unequivocally mandate Route A. "
        "To break this hazardous bias, pathfinding costs must balance distance against statistical danger."
    ))

    flowables.append(h1("2. Mathematical Formulation of the Static Edge Risk Score"))
    flowables.append(p(
        "During graph initialization (`load_graph()`), every edge $e = (u, v)$ is assigned a normalized static risk score $R_{\\text{static}} \\in [0, 1]$ "
        "synthesized from six weighted infrastructural sub-factors:"
    ))
    flowables.append(formula_box(
        "R_{\\text{static}} = 0.20 \\cdot R_{\\text{hw}} + 0.20 \\cdot R_{\\text{speed}} + 0.15 \\cdot R_{\\text{light}} + 0.15 \\cdot R_{\\text{surf}} + 0.10 \\cdot R_{\\text{junc}} + 0.20 \\cdot R_{\\text{acc}}",
        "Static Edge Risk Equation: Synthesizes road classification, speed limit, lighting, surface, junction geometry, and historical blackspots."
    ))
    flowables.append(p("The sub-factor components are computed from actual OpenStreetMap edge tags:"))
    flowables.append(bullet("<b>Highway Risk ($R_{\\text{hw}}$):</b> Motorway=0.85, Trunk=0.75, Primary=0.55, Secondary=0.45, Tertiary=0.35, Residential=0.20, Service=0.15, Living Street=0.10. Default = 0.35."))
    flowables.append(bullet("<b>Speed Limit Risk ($R_{\\text{speed}}$):</b> Normalized against 120 km/h: $R_{\\text{speed}} = \\min\\left(\\frac{\\text{speed}}{120.0}, 1.0\\right)$. Default = 0.35."))
    flowables.append(bullet("<b>Illumination Risk ($R_{\\text{light}}$):</b> Streetlight tag `lit`: `yes` = 0.10, `no` or empty = 0.70, unverified = 0.40."))
    flowables.append(bullet("<b>Surface Quality Risk ($R_{\\text{surf}}$):</b> Asphalt/Paved=0.10, Concrete=0.12, Cobblestone=0.30, Gravel=0.55, Unpaved=0.65, Dirt=0.70. Default = 0.30."))
    flowables.append(bullet("<b>Junction Complexity Risk ($R_{\\text{junc}}$):</b> Roundabout=0.35, Standard Intersection (`junction=yes`)=0.50, Straight segment=0.10."))
    flowables.append(bullet("<b>Historical Blackspot Risk ($R_{\\text{acc}}$):</b> Computed by evaluating whether the edge's midpoint falls within 250 meters of any recorded accident blackspot (see Chapter 9)."))

    flowables.append(h1("3. Dynamic Environmental Augmentation & Weight Function"))
    flowables.append(p(
        "During real-time routing, static risk is augmented by live atmospheric conditions and traffic congestion to yield the <b>Dynamic Risk</b> ($R_{\\text{dyn}}$):"
    ))
    flowables.append(formula_box(
        "R_{\\text{dyn}} = \\min\\left(1.0, R_{\\text{static}} + 0.25 \\cdot R_{\\text{weather}} + 0.20 \\cdot C_{\\text{traffic}}\\right)",
        "Dynamic Risk Formula: Clamped to [0.0, 1.0]. Congestion C in [0, 1]; Weather risk from mapping table."
    ))
    flowables.append(p(
        "Finally, the total dynamic traversal cost $w(u, v)$ evaluated by the A* algorithm across edge $e$ is formulated as:"
    ))
    flowables.append(formula_box(
        "w(u, v) = L \\cdot (1.0 + 1.5 \\cdot C_{\\text{traffic}}) + R_{\\text{dyn}} \\cdot P_{\\text{risk}}",
        "Traversal Cost Function: L = segment length in meters, C = traffic congestion [0, 1], "
        "P_risk = Risk Penalty constant (500 for Safe Route; 0 for Fast Route)."
    ))

    flowables.append(h1("4. The 500-Point Penalty: Shortest vs. Safest Tradeoff"))
    flowables.append(p(
        "The constant $P_{\\text{risk}} = 500$ acts as a mathematical exchange rate between distance and danger. A penalty of 500 signifies that "
        "<b>a motorist is willing to drive up to 500 meters of extra distance to avoid a theoretical 100% maximum-risk road segment ($R=1.0$)</b>. "
        "Consider this verified numerical comparison:"
    ))

    tradeoff_headers = ["Routing Metric", "Direct Dangerous Route (Route A)", "Detour Safe Route (Route B)", "Algorithmic Decision"]
    tradeoff_data = [
        ["Physical Segment Length ($L$)", "1,000 meters", "1,150 meters", "Route A is 150m shorter"],
        ["Dynamic Risk Score ($R_{\\text{dyn}}$)", "0.80 (High Risk Arterial)", "0.20 (Low Risk Residential)", "Route B is 75% safer"],
        ["Fast Route Cost ($P_{\\text{risk}} = 0$)", "$\\text{Cost} = 1000 + (0.80 \\times 0) = \\mathbf{1000}$", "$\\text{Cost} = 1150 + (0.20 \\times 0) = \\mathbf{1150}$", "<b>Fast Route selects Route A</b> (1000 < 1150)"],
        ["Safe Route Cost ($P_{\\text{risk}} = 500$)", "$\\text{Cost} = 1000 + (0.80 \\times 500) = \\mathbf{1400}$", "$\\text{Cost} = 1150 + (0.20 \\times 500) = \\mathbf{1250}$", "<b>Safe Route selects Route B</b> (1250 < 1400)!"],
        ["Result Summary", "Traverses high-collision zone", "Detours safely around blackspot", "<b>Safety-Weighted A* successfully detours!</b>"]
    ]
    flowables.append(create_table(tradeoff_headers, tradeoff_data, [95, 130, 130, 155]))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 8 presented the core algorithm of SafeRoute AI: the Safety-Weighted A* Engine. We dissected the six-part static edge risk formula, "
        "the dynamic weather/congestion adjustment, the 500-point risk penalty formulation, and proved mathematically how the algorithm balances "
        "physical distance against safety.",
        [
            ["Safety-Weighted A*", "An augmented pathfinding algorithm that integrates physical segment length with statistical risk penalties."],
            ["Risk Penalty (500)", "A calibrated mathematical weight translating normalized danger [0, 1] into equivalent distance meters."],
            ["Static Edge Risk", "A baseline infrastructural risk score computed once during graph loading from OpenStreetMap physical tags."],
            ["Dynamic Risk", "Real-time edge risk adjusted for live rainfall, fog, atmospheric conditions, and traffic congestion."],
            ["Trade-off Frontier", "The Pareto-optimal balance point between minimizing journey distance and minimizing exposure to danger."]
        ],
        [
            "Static edge risk synthesizes highway classification (20%), speed (20%), lighting (15%), surface (15%), junctions (10%), and blackspots (20%).",
            "The Safe Route applies `risk_penalty = 500`; the Fast Route applies `risk_penalty = 0`.",
            "Dynamic risk incorporates up to +0.25 for severe weather and +0.20 for heavy traffic congestion.",
            "The 500-point penalty ensures motorists detour around high-risk segments only when the safety gain justifies the extra distance."
        ],
        [
            "What happens to SafeRoute AI's path recommendation if `risk_penalty` is set to 0? What if it is set to 50,000?",
            "Explain why unlit roads (`lit=no`) receive a high risk score of 0.70 while lit roads receive 0.10.",
            "How does the algorithm prevent an edge's dynamic risk score from exceeding 1.0 in extreme stormy traffic conditions?",
            "Can the Safety-Weighted A* algorithm recommend a path that is both shorter and safer than the fast path? Explain.",
            "Why is the Haversine heuristic still admissible when using a weight function that adds a positive 500-point risk penalty?"
        ],
        [
            "Where in `MlService/risk_router.py` is the `RISK_PENALTY = 500` constant defined?",
            "What exact dictionary mapping is used to compute `HIGHWAY_RISK` in `risk_router.py`?",
            "Which function in `risk_router.py` calculates the percentage risk reduction between safe and fast routes?",
            "What JSON key in the `/safe-route` response communicates the verbal recommendation to the driver?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 9: ACCIDENT BLACKSPOT DETECTION & SPATIAL INDEXING
    # =========================================================================
    flowables.extend(chapter_banner(9, "Accident Blackspot Detection & Spatial Indexing"))

    flowables.append(p(
        "Accident blackspots are the primary spatial hazard entities in SafeRoute AI. A blackspot is defined as a specific road location "
        "or intersection that historically registers an abnormally high concentration of severe traffic accidents. To prevent graph pathfinding "
        "from becoming a computational bottleneck, SafeRoute AI deploys high-speed <b>Spatial Indexing via KD-Trees</b>."
    ))

    flowables.append(h1("1. Spatial Representation & The 20 Nagpur Blackspots"))
    flowables.append(p(
        "The project's canonical dataset (`MlService/nagpur_accident_dataset.csv`) details 20 prominent historical accident blackspots across Nagpur. "
        "Each record encapsulates precise WGS84 coordinates, historical crash tallies, and severity ratings:"
    ))

    bs_headers = ["ID", "Location Name", "Latitude", "Longitude", "Historical Crashes", "Severity Level", "Primary Road Type"]
    bs_data = [
        ["1", "Hingna T Point", "21.09967", "78.98012", "58", "High", "Junction (Rain prone)"],
        ["2", "Wardha Road", "21.09012", "79.06018", "54", "High", "Major Junction"],
        ["3", "Chatrapati Square", "21.12234", "79.09428", "52", "High", "High-Volume Junction"],
        ["4", "MIDC Hingna", "21.09109", "78.99955", "49", "High", "Industrial Junction"],
        ["5", "Sitabuldi Junction", "21.14458", "79.08930", "47", "High", "Central Commercial Hub"],
        ["6", "Nandanvan", "21.12893", "79.11995", "43", "High", "Arterial City Road"],
        ["7", "Pratap Nagar", "21.11696", "79.04968", "41", "High", "Congested Junction"],
        ["8", "Dharampeth", "21.12905", "79.06849", "38", "Medium", "Commercial Junction"],
        ["9", "Mankapur", "21.12068", "79.04126", "36", "Medium", "Northern Junction"],
        ["10", "Ravi Nagar", "21.13538", "79.05519", "33", "Medium", "Multi-Leg Junction"],
        ["11", "Sadar", "21.14966", "79.08139", "31", "Medium", "Urban City Road"],
        ["12", "Zero Mile", "21.14596", "79.08835", "29", "Medium", "Central Highway Intersect"],
        ["13", "Ambazari", "21.12788", "78.99032", "26", "Medium", "Lakeside Junction"],
        ["14", "Nagpur Railway Stn", "21.14670", "79.08529", "24", "Low", "Transit Hub Junction"],
        ["15", "Beltarodi", "21.07031", "79.02982", "22", "Low", "Developing Junction"],
        ["16", "Trimurti Nagar", "21.14332", "79.04900", "20", "Low", "Ring Road Intersect"],
        ["17", "Civil Lines", "21.15338", "79.08749", "18", "Low", "Administrative Highway"],
        ["18", "Itwari", "21.15762", "79.10068", "17", "Low", "Old City Commercial Road"],
        ["19", "Butibori", "20.96934", "79.04832", "15", "Low", "Industrial Suburb Road"],
        ["20", "Koradi", "21.25230", "79.00148", "13", "Low", "Thermal Power Junction"]
    ]
    flowables.append(create_table(bs_headers, bs_data, [25, 115, 60, 60, 65, 65, 120]))

    flowables.append(h1("2. High-Performance Spatial Indexing with KD-Trees"))
    flowables.append(p(
        "A road graph contains tens of thousands of edges. If the system performed a naive linear scan over all blackspots for every edge midpoint, "
        "graph annotation would require $\\mathcal{O}(|E| \\times B)$ operations, freezing server startup. "
        "To achieve instantaneous lookups, SafeRoute AI builds a <b>2-Dimensional KD-Tree (k-dimensional tree)</b> using `scipy.spatial.cKDTree`:"
    ))
    flowables.append(bullet("<b>Tree Construction:</b> The 20 blackspot coordinate pairs $(\\text{lat}_i, \\text{lon}_i)$ are partitioned into a balanced binary search tree in $\\mathcal{O}(B \\log B)$ time."))
    flowables.append(bullet("<b>Range Ball Query:</b> To find hazard zones affecting an edge midpoint $(u_{\\text{lat}}, u_{\\text{lon}})$, the system executes `tree.query_ball_point([lat, lon], radius_degrees)`. This returns candidate indices in $\\mathcal{O}(\\log B)$ time, bypassing linear checks completely."))
    flowables.append(bullet("<b>Fallback Linear Scan:</b> If SciPy is missing from the environment, `_load_blackspot_tree()` catches the `ImportError` and falls back to a linear scan, guaranteeing zero deployment crashes."))

    flowables.append(h1("3. Distance Decay Formula (250m Influence Perimeter)"))
    flowables.append(p(
        "Accidents do not affect road segments uniformly; danger decays sharply as distance from the blackspot center increases. "
        "SafeRoute AI implements a linear <b>Distance Decay Model</b> over a calibrated 250-meter radius ($R_{\\text{max}} = 250m$):"
    ))
    flowables.append(formula_box(
        "S_{\\text{base}} = \\min\\left(1.0, S_{\\text{severity}} \\cdot (0.5 + 0.5 \\cdot \\frac{\\text{crashes}}{10})\\right)\n"
        "S_{\\text{decayed}} = S_{\\text{base}} \\cdot \\left(1.0 - \\frac{d}{R_{\\text{max}}}\\right) \\quad \\text{for } d \\le 250m",
        "Blackspot Influence Decay Equation: S_severity = High: 1.0, Medium: 0.75, Low: 0.50; d = Haversine distance to midpoint."
    ))
    flowables.append(p(
        "If a street midpoint is 50 meters from Hingna T Point ($S_{\\text{base}} = 1.0$), its blackspot risk score is $1.0 \\cdot (1 - 50/250) = 0.80$. "
        "If it is 250 meters away, its influence drops to $0.0$, ensuring only proximate road links absorb safety penalties."
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 9 analyzed accident blackspots and geospatial indexing in SafeRoute AI. We examined the 20 canonical blackspots of Nagpur, "
        "the $\\mathcal{O}(\\log B)$ query acceleration achieved via SciPy KD-Trees, and the 250-meter linear distance decay formulation used "
        "to penalize nearby street segments.",
        [
            ["KD-Tree (k-d tree)", "A space-partitioning data structure for organizing points in k-dimensional space for rapid range searches."],
            ["query_ball_point", "A spatial method that retrieves all points lying within a specified Euclidean radius of a query coordinate."],
            ["Distance Decay", "The mathematical reduction in geographical hazard influence as spatial distance increases."],
            ["Influence Perimeter (250m)", "The maximum radial distance around a blackspot within which road segments absorb accident penalties."],
            ["Severity Scaling", "Weighting factor mapping categorical risk tiers (High=1.0, Medium=0.75, Low=0.50) to numerical bases."]
        ],
        [
            "SafeRoute AI evaluates 20 verified historical accident blackspots across metropolitan Nagpur.",
            "Hingna T Point (58 crashes) and Wardha Road (54 crashes) represent the highest historical fatality clusters.",
            "KD-Trees reduce spatial lookup complexity from $\\mathcal{O}(|E| \\times B)$ to $\\mathcal{O}(|E| \\log B)$.",
            "Danger attenuates linearly to 0 at 250 meters from the blackspot center."
        ],
        [
            "Why is a 2D KD-Tree significantly faster than iterating over an array of latitude/longitude coordinates?",
            "What occurs if the distance $d$ between an edge midpoint and a blackspot exceeds 250 meters?",
            "How does `_node_blackspot_score()` in `risk_router.py` handle multiple overlapping blackspots?",
            "Why does `risk_router.py` convert 250 meters to degrees by dividing by 100,000 in KD-Tree queries?",
            "How do blackspot markers render on the React Leaflet map interface in `MapPage.jsx`?"
        ],
        [
            "Which CSV file contains the canonical blackspot coordinates loaded by `_load_blackspot_tree()`?",
            "What severity score multiplier is assigned to 'High' risk blackspots in `risk_router.py`?",
            "Which React hook in `saferoute-ui/src/hooks/` detects if a driver is approaching a blackspot on their route?",
            "What visual pulsing animation is applied to High-risk blackspot markers in `NavigatePage.jsx`?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 10: WEATHER & TIME-BASED MULTI-FACTOR ANALYSIS
    # =========================================================================
    flowables.extend(chapter_banner(10, "Weather & Time-Based Multi-Factor Analysis"))

    flowables.append(p(
        "Roadway safety is intrinsically dynamic; an asphalt boulevard that is safe on a sunny Sunday afternoon becomes exceptionally dangerous "
        "during a torrential monsoon storm at 19:00 on a weekday. SafeRoute AI captures these dynamics by bridging external weather and traffic "
        "telemetry with temporal risk rules."
    ))

    flowables.append(h1("1. External API Integration Architecture"))
    flowables.append(p(
        "The Java Spring Boot backend hosts two dedicated proxy services designed to ingest live environmental telemetry:"
    ))
    flowables.append(bullet("<b>WeatherService (`/api/weather`):</b> Communicates with the <b>OpenWeatherMap API</b> (`api.openweathermap.org/data/2.5/weather`) using metric units to retrieve atmospheric condition strings (`Rain`, `Clear`, `Fog`), temperature, and relative humidity."))
    flowables.append(bullet("<b>TrafficService (`/api/traffic`):</b> Communicates with the <b>TomTom Flow API</b> (`api.tomtom.com/traffic/services/4/flowSegmentData`) to retrieve current observed vehicular velocity (`currentSpeed`) and uncongested baseline velocity (`freeFlowSpeed`)."))

    flowables.append(h2("Defensive Mock Fallback Implementation"))
    flowables.append(p(
        "A critical resilience feature of SafeRoute AI is its <b>Mock Fallback Architecture</b>. Third-party cloud APIs require commercial API keys "
        "and are prone to network throttling or outages. If `weather.api.key` or `traffic.api.key` is missing or unconfigured in `application.properties`, "
        "the services do NOT throw 500 errors. Instead, they gracefully return deterministic baseline payloads:"
    ))
    flowables.append(code_box(
        "// From WeatherService.java:\n"
        "if (apiKey == null || apiKey.isBlank()) {\n"
        "    return Map.of(\n"
        "        \"weather\", \"CLEAR\",\n"
        "        \"temperature\", 25.0,\n"
        "        \"humidity\", 60,\n"
        "        \"description\", \"Weather API key not configured\",\n"
        "        \"mock\", true\n"
        "    );\n"
        "}",
        language="java"
    ))

    flowables.append(h1("2. Mathematical Normalization in Python (`_live_conditions`)"))
    flowables.append(p(
        "When environmental payloads reach Python Flask's routing engine, `_live_conditions()` normalizes diverse telemetry into standardized "
        "mathematical weights $C_{\\text{traffic}} \\in [0, 1]$ and $R_{\\text{weather}} \\in [0, 1]$:"
    ))
    flowables.append(h2("Traffic Congestion Formulation"))
    flowables.append(formula_box(
        "C_{\\text{traffic}} = \\max\\left(0.0, \\min\\left(1.0, 1.0 - \\frac{v_{\\text{current}}}{v_{\\text{free\\_flow}}}\\right)\\right)",
        "Congestion Index Equation: Evaluates velocity deficit. Returns 0.0 when traffic flows freely (v_current = v_free); 1.0 at gridlock (v_current = 0)."
    ))
    flowables.append(h2("Atmospheric Condition Penalty Mapping"))
    flowables.append(p("The engine maps normalized weather condition strings to empirically calibrated risk multipliers:"))

    w_headers = ["Observed Weather Condition", "Assigned Risk Multiplier ($R_{\\text{weather}}$)", "Physical Driving Rationale"]
    w_data = [
        ["THUNDERSTORM", "0.90", "Severe hydroplaning risk, flash flooding, and near-zero visibility"],
        ["FOG", "0.70", "Critical visual impairment, delayed braking reaction times"],
        ["RAIN", "0.65", "Reduced pavement friction, increased stopping distances"],
        ["SNOW", "0.60", "Loss of tire traction and vehicle skidding (conceptual mapping)"],
        ["SMOKE / DUST / SAND", "0.45 – 0.50", "Particulate air pollution obscuring traffic signals"],
        ["DRIZZLE / MIST / HAZE", "0.35 – 0.45", "Moderate road slickness and atmospheric haze"],
        ["CLOUDS / CLOUDY", "0.15", "Overcast skies with dry pavement and normal braking"],
        ["CLEAR", "0.00", "Optimal visual and pavement traction conditions"]
    ]
    flowables.append(create_table(w_headers, w_data, [130, 95, 285]))

    flowables.append(h1("3. Temporal Risk Assessment Windows"))
    flowables.append(p(
        "In `ml_model.py` and `risk_router.py`, the 24-hour diurnal cycle is divided into distinct operational hazard windows:"
    ))
    flowables.append(bullet("<b>Night Window (`is_night = 1`):</b> Hours $\\ge 20$ (8:00 PM) or $\\le 5$ (5:00 AM). Captures driver fatigue, diminished natural illumination, headlight glare, and higher speeds on uncrowded roads."))
    flowables.append(bullet("<b>Morning Rush Peak (`is_peak = 1`):</b> Hours 8:00 to 10:00 AM. High commuter volume, transit stress, and aggressive merging."))
    flowables.append(bullet("<b>Evening Rush Peak (`is_peak = 1`):</b> Hours 17:00 to 20:00 (5:00 PM to 8:00 PM). Peak traffic density combining commuter congestion with twilight transition."))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 10 explored dynamic environmental telemetry in SafeRoute AI. We examined the Spring Boot OpenWeatherMap and TomTom proxy services, "
        "the mock fallback design, the mathematical congestion formula, the weather risk penalty mapping table, and diurnal temporal risk windows.",
        [
            ["Congestion Index", "A normalized metric [0, 1] representing the fractional reduction in traffic speed relative to free-flow baseline."],
            ["Mock Fallback", "A defensive software pattern that returns pre-configured mock data when external cloud dependencies are unavailable."],
            ["Free Flow Speed", "The uninhibited legal travel speed observed on a road segment in the total absence of traffic congestion."],
            ["Diurnal Risk Window", "Temporal intervals within the 24-hour day exhibiting statistically elevated accident probabilities."],
            ["Hydroplaning", "A physical hazard where a layer of water builds up between tires and road surface, leading to loss of control."]
        ],
        [
            "Spring Boot proxies external weather and traffic APIs to keep client requests authenticated and secure.",
            "Absence of external API keys triggers graceful mock fallbacks, guaranteeing zero service interruption.",
            "Congestion is normalized via $1.0 - (v_{\\text{current}} / v_{\\text{free\\_flow}})$.",
            "Thunderstorm (0.90), Fog (0.70), and Rain (0.65) introduce substantial dynamic routing penalties."
        ],
        [
            "Why does SafeRoute AI proxy weather and traffic requests through Spring Boot rather than calling them directly from React?",
            "What happens if TomTom API returns a `freeFlowSpeed` of 0? How does `_live_conditions()` prevent division by zero?",
            "Explain why nighttime driving (`is_night = 1`) increases collision severity despite lower traffic volumes.",
            "How does rain alter the physical coefficient of friction between vehicular tires and asphalt pavements?",
            "In the current UI implementation, are live weather conditions automatically fetched prior to route calculation, or is it partial?"
        ],
        [
            "What default temperature and weather condition is returned by `WeatherService.java` when no API key is set?",
            "What default speeds (`currentSpeed`, `freeFlowSpeed`) are returned by `TrafficService.java` in mock mode?",
            "Where in `MlService/risk_router.py` is the `WEATHER_RISK` dictionary declared?",
            "What status label is assigned to live weather integration in the project architecture guide?"
        ]
    ))
    flowables.append(PageBreak())

    return flowables
