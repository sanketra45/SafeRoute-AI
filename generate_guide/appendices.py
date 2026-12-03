"""
SafeRoute AI Study Guide - Appendices A to H
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, USABLE_WIDTH, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT,
    p, bullet, num_item, h1, h2, h3, chapter_banner, callout, code_box,
    formula_box, create_table
)

def get_appendices():
    flowables = []

    # =========================================================================
    # APPENDIX A: COMPLETE TECHNICAL GLOSSARY
    # =========================================================================
    flowables.extend(chapter_banner("A", "Complete Technical Glossary (45+ Core Terms)"))

    glossary_data = [
        ["A* Search Algorithm", "A graph search algorithm that finds the shortest path between nodes by evaluating f(n) = g(n) + h(n)."],
        ["Accident Blackspot", "A geographical roadway location exhibiting a statistically high frequency of severe vehicular collisions."],
        ["Admissibility", "The property of an A* heuristic that guarantees it never overestimates the true remaining distance/cost to the goal."],
        ["Argmax", "Mathematical function returning the index corresponding to the largest numerical value in a probability distribution."],
        ["BCrypt", "A cryptographic key derivation function based on the Blowfish cipher, designed for slow, secure password hashing."],
        ["Bootstrap Aggregating (Bagging)", "Ensemble ML technique that trains models on random data subsets sampled with replacement."],
        ["CartoDB Positron / Dark Matter", "Popular high-contrast minimalist raster tile basemaps optimized for daytime and nocturnal visualization."],
        ["cKDTree", "SciPy's C-optimized spatial binary tree for rapid nearest-neighbor and ball-point range queries in k-dimensional space."],
        ["Cold Start", "Latency delay experienced when an idle cloud container or serverless function initializes upon receiving a request."],
        ["Confusion Matrix", "A specific table layout allowing visualization of the performance of a supervised classification algorithm."],
        ["CORS (Cross-Origin Resource Sharing)", "A browser security mechanism using HTTP headers to permit scripts on one domain to access resources on another."],
        ["Decision Tree", "A non-parametric supervised model that splits data into branch partitions based on feature purity tests."],
        ["Distance Decay", "A geographic principle where the influence of a hazard attenuates as spatial distance from its epicenter increases."],
        ["Docker Multi-Stage Build", "A containerization technique using multiple FROM statements to separate build tools from the final runtime image."],
        ["EPSG:3857 (Web Mercator)", "The standard projected coordinate system used by web mapping systems (Google Maps, OSM, Leaflet)."],
        ["Equirectangular Projection", "A localized flat-plane projection approximating short geographic segments without spherical trigonometry."],
        ["F1-Score", "The harmonic mean of precision and recall: 2 * (Precision * Recall) / (Precision + Recall)."],
        ["FetchType.LAZY", "JPA loading strategy where related entities are fetched from the database only when explicitly accessed."],
        ["Gini Impurity", "A metric measuring the probability of a randomly chosen element being misclassified in a subset: 1 - sum(p_i^2)."],
        ["Gunicorn", "A Python WSGI HTTP server for UNIX that manages concurrent worker processes and threads."],
        ["Haversine Formula", "A spherical trigonometric equation computing the great-circle distance between two GPS coordinates."],
        ["Idempotence", "An API property where making identical requests repeatedly has the exact same side-effect as a single call."],
        ["Inversion of Control (IoC)", "Design principle where framework code manages the lifecycle and instantiation of application objects."],
        ["JJWT (Java JWT)", "A pure Java library used by SafeRoute AI to construct, sign, and verify JSON Web Tokens."],
        ["Joblib", "A set of Python tools providing lightweight pipelining and high-efficiency serialization of NumPy arrays and ML models."],
        ["JSON Web Token (JWT)", "A compact, URL-safe means of representing claims to be transferred between two parties statelessly."],
        ["Least Recently Used (LRU)", "A caching algorithm that evicts the least recently accessed items first when cache limits are reached."],
        ["Leaflet", "The leading open-source JavaScript library for mobile-friendly interactive web maps and vector rendering."],
        ["Mock Fallback", "A defensive design pattern where an application returns mock data when an external cloud dependency fails."],
        ["MultiDiGraph", "A network graph permitting multiple directed edges between the same pair of source and target nodes."],
        ["NetworkX", "A Python package for the creation, manipulation, and study of the structure, dynamics, and functions of complex networks."],
        ["One-Way Street", "A roadway where vehicular transit is permitted in a single direction, enforced in graphs via directed edges."],
        ["OpenStreetMap (OSM)", "A collaborative, open-source geospatial project creating a free editable geographic database of the world."],
        ["OSMnx", "A Python package that downloads spatial geometries from OpenStreetMap and models them as NetworkX graphs."],
        ["OSRM (Open Source Routing Machine)", "A high-performance C++ routing engine; used in SafeRoute AI as an emergency client fallback."],
        ["Out-of-Bag (OOB) Error", "A method of measuring the prediction error of bagged ensemble models using samples not chosen in the bootstrap."],
        ["Photon (Komoot)", "An open-source geocoding search service based on OpenStreetMap data, converting place queries to coordinates."],
        ["Polyline", "A vector line on a digital map formed by connecting an ordered list of geographic latitude/longitude coordinates."],
        ["Precision", "The fraction of relevant instances among the retrieved instances: TP / (TP + FP)."],
        ["Recall (Sensitivity)", "The fraction of relevant instances that were retrieved: TP / (TP + FN)."],
        ["Random Forest", "An ensemble learning method operating by constructing a multitude of decision trees at training time."],
        ["RestTemplate", "Spring's central class for client-side synchronous HTTP access, simplifying communication with RESTful services."],
        ["Risk Penalty (500)", "A calibrated constant converting normalized danger into equivalent distance meters during A* graph search."],
        ["Spatial Partitioning", "The process of dividing a geometric dataset into non-overlapping or overlapping spatial bounding boxes."],
        ["STOMP Broker", "Simple Text Oriented Messaging Protocol broker managing publish-subscribe destinations over WebSockets."],
        ["Supabase", "An open-source cloud backend platform providing managed PostgreSQL databases with connection pooling."],
        ["Vite", "A next-generation frontend build tool that provides instant server start and lightning-fast Hot Module Replacement."]
    ]
    flowables.append(create_table(["Technical Term", "Definitive Engineering Definition in SafeRoute AI"], glossary_data, [130, USABLE_WIDTH - 130]))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX B: MASTER MATHEMATICAL & ALGORITHMIC FORMULAS
    # =========================================================================
    flowables.extend(chapter_banner("B", "Master Mathematical & Algorithmic Formulas"))

    flowables.append(h2("1. Great-Circle Haversine Geodesic Distance"))
    flowables.append(formula_box(
        "a = \\sin^2\\left(\\frac{\\Delta \\phi}{2}\\right) + \\cos(\\phi_1) \\cos(\\phi_2) \\sin^2\\left(\\frac{\\Delta \\lambda}{2}\\right)\n"
        "d = 2 R \\arcsin\\left(\\sqrt{a}\\right)",
        "phi = latitude in radians; lambda = longitude in radians; R = 6,371,000 meters. Admissible heuristic for A*."
    ))

    flowables.append(h2("2. A* Evaluation & Safety-Weighted Traversal Cost"))
    flowables.append(formula_box(
        "f(n) = g(n) + h(n)\n"
        "w(u, v) = L \\cdot (1.0 + 1.5 \\cdot C_{\\text{traffic}}) + R_{\\text{dyn}} \\cdot P_{\\text{risk}}",
        "L = segment length (meters); C = traffic congestion [0, 1]; P_risk = 500 (Safe) or 0 (Fast); R_dyn = dynamic risk [0, 1]."
    ))

    flowables.append(h2("3. Dynamic Environmental Risk"))
    flowables.append(formula_box(
        "R_{\\text{dyn}} = \\min\\left(1.0, R_{\\text{static}} + 0.25 \\cdot R_{\\text{weather}} + 0.20 \\cdot C_{\\text{traffic}}\\right)",
        "R_static in [0, 1]; R_weather from condition table (0.0 to 0.90); C_traffic = max(0, min(1, 1 - v_curr / v_free))."
    ))

    flowables.append(h2("4. Static Edge Risk Scoring"))
    flowables.append(formula_box(
        "R_{\\text{static}} = 0.20 R_{\\text{hw}} + 0.20 R_{\\text{speed}} + 0.15 R_{\\text{light}} + 0.15 R_{\\text{surf}} + 0.10 R_{\\text{junc}} + 0.20 R_{\\text{acc}}",
        "Weights: Highway 20%, Speed 20%, Lighting 15%, Surface 15%, Junction 10%, Blackspot 20%."
    ))

    flowables.append(h2("5. Blackspot Linear Distance Decay (250m Radius)"))
    flowables.append(formula_box(
        "S_{\\text{decayed}} = S_{\\text{base}} \\cdot \\left(1.0 - \\frac{d}{250}\\right) \\quad \\text{for } d \\le 250m; \\quad S_{\\text{decayed}} = 0 \\quad \\text{for } d > 250m",
        "S_base = min(1.0, S_severity * (0.5 + 0.5 * crashes/10)); d = Haversine distance from blackspot center."
    ))

    flowables.append(h2("6. Machine Learning Split & Evaluation Metrics"))
    flowables.append(formula_box(
        "I_G(p) = 1 - \\sum_{i=1}^{C} p_i^2 \\qquad \\text{Accuracy} = \\frac{TP + TN}{TP + TN + FP + FN}\n"
        "\\text{Precision} = \\frac{TP}{TP + FP} \\qquad \\text{Recall} = \\frac{TP}{TP + FN} \\qquad \\text{F1} = 2 \\cdot \\frac{\\text{Precision} \\cdot \\text{Recall}}{\\text{Precision} + \\text{Recall}}",
        "Gini impurity for node splits; standard classification performance metrics."
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX C: MASTER ALGORITHMIC SPECIFICATIONS
    # =========================================================================
    flowables.extend(chapter_banner("C", "Master Algorithm Specifications & Pseudocode"))

    flowables.append(h2("Algorithm 1: Safety-Weighted A* Pathfinding (`compute_safe_route`)"))
    sw_pseudo = (
        "Algorithm: ComputeSafeRoute(G, origin, dest, risk_penalty, live_conditions)\n"
        "1.  u_start <- SnapToNearestNode(G, origin.lat, origin.lng)\n"
        "2.  u_goal  <- SnapToNearestNode(G, dest.lat, dest.lng)\n"
        "3.  if u_start == u_goal then return Error('Origin and destination snap to identical node')\n"
        "4.  congestion, weather_risk <- NormalizeLiveConditions(live_conditions)\n"
        "5.  Define WeightFunction(u, v, edge_data):\n"
        "       L <- edge_data['length']\n"
        "       r_base <- edge_data['risk_score']\n"
        "       r_dyn  <- min(1.0, r_base + 0.25 * weather_risk + 0.20 * congestion)\n"
        "       return L * (1.0 + 1.5 * congestion) + r_dyn * risk_penalty\n"
        "6.  Define Heuristic(u, goal):\n"
        "       return HaversineDistance(u.lat, u.lng, goal.lat, goal.lng)\n"
        "7.  path_nodes <- NetworkX_AStar(G, source=u_start, target=u_goal, heuristic=Heuristic, weight=WeightFunction)\n"
        "8.  path_coords <- [NodeCoordinates(n) for n in path_nodes]\n"
        "9.  dist_m, edge_risks <- CalculatePathMetrics(G, path_nodes, WeightFunction)\n"
        "10. return {success: true, route_coords: path_coords, total_dist_km: dist_m / 1000.0, avg_risk: mean(edge_risks)}"
    )
    flowables.append(code_box(sw_pseudo, language="text"))

    flowables.append(h2("Algorithm 2: Vector Polyline Projection Lookahead (`useRouteBlackspotAlert`)"))
    vec_pseudo = (
        "Algorithm: ProjectDriverOntoRoute(point, route_polyline)\n"
        "1.  best_candidate <- null\n"
        "2.  accumulated_route_distance <- 0\n"
        "3.  for each segment (A, B) in route_polyline:\n"
        "4.      ref_lat <- radians((A.lat + B.lat + point.lat) / 3)\n"
        "5.      dx <- (B.lng - A.lng) * EarthRadius * cos(ref_lat) * (pi / 180)\n"
        "6.      dy <- (B.lat - A.lat) * EarthRadius * (pi / 180)\n"
        "7.      px <- (point.lng - A.lng) * EarthRadius * cos(ref_lat) * (pi / 180)\n"
        "8.      py <- (point.lat - A.lat) * EarthRadius * (pi / 180)\n"
        "9.      fraction <- max(0.0, min(1.0, (px * dx + py * dy) / (dx^2 + dy^2)))\n"
        "10.     snapped_point <- A + fraction * (B - A)\n"
        "11.     perp_dist <- Haversine(point, snapped_point)\n"
        "12.     along_dist <- accumulated_route_distance + Haversine(A, B) * fraction\n"
        "13.     if perp_dist < best_candidate.perp_dist then\n"
        "14.         best_candidate <- {distanceFromRoute: perp_dist, distanceAlongRoute: along_dist}\n"
        "15.     accumulated_route_distance += Haversine(A, B)\n"
        "16. return best_candidate"
    )
    flowables.append(code_box(vec_pseudo, language="text"))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX D: QUICK API ENDPOINT & ACCESS CONTROL MATRIX
    # =========================================================================
    flowables.extend(chapter_banner("D", "Quick API Endpoint & Access Control Matrix"))

    api_matrix_headers = ["Verb", "Endpoint URL", "Service Host", "Auth Level", "Timeout", "Primary Purpose"]
    api_matrix_data = [
        ["POST", "/api/auth/register", "Spring Boot (8080)", "Public", "15s", "User registration with BCrypt hashing"],
        ["POST", "/api/auth/login", "Spring Boot (8080)", "Public", "15s", "User login issuing 24-hr Bearer JWT"],
        ["POST", "/api/auth/init-admin", "Spring Boot (8080)", "Secret Guarded", "15s", "Bootstrap first administrator account"],
        ["GET", "/api/hazards", "Spring Boot (8080)", "Public", "15s", "Retrieve all active reported hazards"],
        ["POST", "/api/hazards", "Spring Boot (8080)", "JWT Required", "15s", "Report new hazard & broadcast WebSocket"],
        ["PUT", "/api/hazards/{id}/upvote", "Spring Boot (8080)", "JWT Required", "15s", "Increment hazard verification upvotes"],
        ["PUT", "/api/hazards/{id}/resolve", "Spring Boot (8080)", "ROLE_ADMIN", "15s", "Resolve hazard (admin moderation)"],
        ["POST", "/api/safe-route", "Spring Boot (8080)", "JWT Required", "90s", "Proxy route request to Flask ML service"],
        ["POST", "/api/predict-risk", "Spring Boot (8080)", "JWT Required", "45s", "Proxy risk inference request to Flask"],
        ["GET", "/api/weather", "Spring Boot (8080)", "Public", "15s", "OpenWeatherMap proxy with mock fallback"],
        ["GET", "/api/traffic", "Spring Boot (8080)", "Public", "15s", "TomTom Flow proxy with mock fallback"],
        ["GET", "/api/admin/stats", "Spring Boot (8080)", "ROLE_ADMIN", "15s", "Retrieve system KPI stats & totals"],
        ["GET", "/api/admin/users", "Spring Boot (8080)", "ROLE_ADMIN", "15s", "List all registered platform users"],
        ["PUT", "/api/admin/users/{id}/*", "Spring Boot (8080)", "ROLE_ADMIN", "15s", "Activate or deactivate user account"],
        ["GET", "/health", "Python Flask (5001)", "Public", "90s", "Readiness check: model, tiles, routing"],
        ["POST", "/predict-risk", "Python Flask (5001)", "Public", "45s", "Random Forest 3-class risk inference"],
        ["POST", "/safe-route", "Python Flask (5001)", "Public", "90s", "Dual A* pathfinding over lazy tiles"],
        ["GET", "/geocode", "Python Flask (5001)", "Public", "15s", "Komoot Photon address search proxy"],
        ["GET", "/blackspots", "Python Flask (5001)", "Public", "15s", "Streams CSV blackspots with risk filters"],
        ["GET", "/tiles/status", "Python Flask (5001)", "Public", "15s", "Tile cache memory & status inspection"]
    ]
    flowables.append(create_table(api_matrix_headers, api_matrix_data, [45, 120, 95, 75, 45, 131]))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX E: TOP 15 MOST CRITICAL SOURCE CODE FILES
    # =========================================================================
    flowables.extend(chapter_banner("E", "Top 15 Most Critical Source Code Files"))

    files_headers = ["Rank", "Source File Path", "Language", "Key Architectural Component & Why It Matters"]
    files_data = [
        ["1", "MlService/risk_router.py", "Python", "Heart of SafeRoute AI: implements static edge risk scoring, KD-Trees, and A* 500-pt penalty."],
        ["2", "MlService/tile_router.py", "Python", "Cloud OOM solution: manages 16-tile lazy GraphML loading, boundary overlap, and LRU cache."],
        ["3", "MlService/ml_model.py", "Python", "Model training: data cleaning, label encoding, feature engineering, and Random Forest training."],
        ["4", "MlService/ml_service.py", "Python", "Flask REST microservice: serves /health, /predict-risk, /safe-route, and geocoding proxy."],
        ["5", "src/.../service/MlService.java", "Java", "Spring Boot gateway bridge: calls Flask via mlRestTemplate with 90s read timeout."],
        ["6", "src/.../config/SecurityConfig.java", "Java", "Stateless security: disables CSRF, enables CORS, enforces Bearer JWT and ROLE_ADMIN."],
        ["7", "src/.../config/AppConfig.java", "Java", "Infrastructure beans: configures mlRestTemplate (10s/90s) and CORS allowed origins."],
        ["8", "src/.../security/JwtAuthFilter.java", "Java", "Per-request filter: intercepts Authorization header, validates JWT, binds SecurityContext."],
        ["9", "src/.../controller/RoutingController.java", "Java", "REST endpoint: receives route requests from React and forwards to MlService.java."],
        ["10", "saferoute-ui/src/services/api.js", "JavaScript", "Unified frontend client: handles Bearer token injection, timeouts, and public OSRM fallback."],
        ["11", "saferoute-ui/src/pages/NavigatePage.jsx", "JavaScript", "Navigation screen: address search autocomplete, dual polyline display, live GPS navigation."],
        ["12", "saferoute-ui/src/hooks/useRouteBlackspotAlert.js", "JavaScript", "Lookahead hook: projects vehicle and blackspots onto route polyline with vector dot product."],
        ["13", "src/.../service/HazardService.java", "Java", "Hazard business logic: persists reports to PostgreSQL and broadcasts to STOMP /topic/hazards."],
        ["14", "MlService/build_tiles_from_graphml.py", "Python", "Build-time partitioner: streams source GraphML and generates 16 tiles during Docker build."],
        ["15", "Dockerfile & MlService/Dockerfile", "Docker", "Multi-stage builds: optimizes Java JRE runtime and enforces Python thread pinning/tile assertions."]
    ]
    flowables.append(create_table(files_headers, files_data, [28, 160, 55, 268]))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX F: FINAL 1-DAY VIVA REVISION CHEAT SHEET
    # =========================================================================
    flowables.extend(chapter_banner("F", "Final 1-Day Viva Revision Cheat Sheet"))

    flowables.append(p("<b>READ THIS ON THE MORNING OF YOUR EXAMINATION. High-yield facts for instantaneous recall:</b>"))
    flowables.append(bullet("<b>Project Name:</b> SafeRoute AI – AI-Powered Road Accident Risk Prediction and Safe Route Recommendation System."))
    flowables.append(bullet("<b>Geographical Focus:</b> Nagpur, Maharashtra (Bounding Box: 21.06°N–21.23°N, 79.00°E–79.18°E)."))
    flowables.append(bullet("<b>Dataset Facts:</b> 20 canonical blackspots in `nagpur_accident_dataset.csv`. Top blackspot: Hingna T Point (58 crashes)."))
    flowables.append(bullet("<b>ML Model:</b> Random Forest Classifier (100 trees, max_depth=10, balanced weights, random_state=42)."))
    flowables.append(bullet("<b>Features (10):</b> lat, lon, hour, weather_enc, road_enc, density_enc, accidents, is_night, is_peak, is_bad_weather."))
    flowables.append(bullet("<b>Classes (3):</b> High, Medium, Low risk. Evaluated via `predict_proba()` returning probability confidence."))
    flowables.append(bullet("<b>Accuracy Truth:</b> 100% on 5-record holdout test split (25% of 20). Exploratory proof of pipeline, not production proof."))
    flowables.append(bullet("<b>A* Weight Formula:</b> `w = length * (1.0 + 1.5 * congestion) + dynamic_risk * risk_penalty`."))
    flowables.append(bullet("<b>Risk Penalty:</b> 500 for Safe Route; 0 for Fast Route. Exchange rate: willing to drive 500m detour to avoid max danger."))
    flowables.append(bullet("<b>A* Heuristic:</b> Pure Haversine great-circle distance. Admissible because straight-line <= actual road distance."))
    flowables.append(bullet("<b>Blackspot KD-Tree:</b> SciPy 2D KD-Tree with 250m influence radius. Linear decay: `score * (1.0 - d/250)`."))
    flowables.append(bullet("<b>Lazy Tiles:</b> 16 overlapping GraphML tiles (4x4 grid) with 0.005° (~500m) overlap, LRU cache bounded to 1 tile in RAM."))
    flowables.append(bullet("<b>Security:</b> Java 17 Spring Boot 3.4.6, BCrypt hashing (10 rounds), stateless 24-hr Bearer JWT, `ROLE_ADMIN` checks."))
    flowables.append(bullet("<b>Database:</b> PostgreSQL 15+ on Supabase (ap-south-1). 3 tables: `users`, `reported_hazards`, `accident_records`."))
    flowables.append(bullet("<b>Emergency Fallback:</b> If ML service times out (>90s), React queries public OSRM demo server for basic navigation."))
    flowables.append(bullet("<b>Testing:</b> 25 passing Pytest tests in Python; JUnit 5 + MockMvc with in-memory H2 in Spring Boot."))
    flowables.append(bullet("<b>Deployment:</b> Vercel (React 18 SPA) + Render Docker (Spring Boot & Python Flask) + Supabase (PostgreSQL)."))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX G: 15-DAY STRUCTURED PROJECT MASTERY STUDY PLAN
    # =========================================================================
    flowables.extend(chapter_banner("G", "15-Day Structured Project Mastery Study Plan"))

    plan_headers = ["Day", "Daily Learning Module", "Core Activities & Codebase Files to Inspect", "Mastery Goal"]
    plan_data = [
        ["Day 1", "Project Overview & Problem", "Read Chapters 1 & 2. Memorize the 1-minute and 3-minute presentation scripts.", "Deliver elevator pitch smoothly without notes."],
        ["Day 2", "Tech Stack & Microservices", "Read Chapter 3. Inspect `pom.xml`, `requirements.txt`, and `package.json`.", "Explain why Python and Java were both chosen."],
        ["Day 3", "ML Theory & Data Prep", "Read Chapter 4. Inspect `nagpur_accident_dataset.csv` and `load_clean_blackspots()`.", "Understand LabelEncoding and feature engineering."],
        ["Day 4", "Random Forest Training", "Read Chapter 5. Step through `ml_model.py` and run training script locally.", "Explain Bagging, Gini impurity, and 100% accuracy."],
        ["Day 5", "Risk Prediction Engine", "Read Chapter 6. Inspect `ml_service.py:predict()` and test with Postman / curl.", "Explain feature vector assembly and `predict_proba`."],
        ["Day 6", "Graph Theory & Dijkstra/A*", "Read Chapter 7. Solve a 5-node A* problem on paper using Haversine heuristic.", "Prove heuristic admissibility to examiners."],
        ["Day 7", "Safety-Weighted Routing", "Read Chapter 8. Study `risk_router.py:compute_safe_route()` and formulas.", "Explain static vs dynamic risk and 500-pt penalty."],
        ["Day 8", "Blackspots & KD-Trees", "Read Chapter 9. Inspect `_load_blackspot_tree()` and 250m decay formula.", "Explain why KD-Trees achieve O(log B) lookups."],
        ["Day 9", "Weather & Congestion", "Read Chapter 10. Inspect `WeatherService.java`, `TrafficService.java`, and mocks.", "Explain the congestion speed formula."],
        ["Day 10", "Lazy Tile Subsystem", "Read Chapter 11. Study `tile_router.py` and `build_tiles_from_graphml.py`.", "Explain how 16 tiles solved cloud OOM errors."],
        ["Day 11", "Spring Boot & Security", "Read Chapter 12. Trace `SecurityConfig.java`, `JwtAuthFilter`, and `JwtUtil`.", "Explain stateless Bearer token validation."],
        ["Day 12", "React UI & Leaflet GIS", "Read Chapters 13 & 14. Inspect `App.jsx`, `MapPage.jsx`, and `NavigatePage.jsx`.", "Explain state-driven routing and Leaflet layers."],
        ["Day 13", "Database & SQL / JPA", "Read Chapter 15. Inspect entities (`User`, `ReportedHazard`) and Supabase setup.", "Draw the ER diagram on a whiteboard."],
        ["Day 14", "Features, APIs & Testing", "Read Chapters 16, 17, 18. Run `pytest MlService` and Java tests.", "Verify all 25 Python tests pass locally."],
        ["Day 15", "DevOps, Viva & Traps", "Read Chapters 19, 20, 21. Rehearse answering all 10 Examiner Trap questions.", "100% ready for university examination!"]
    ]
    flowables.append(create_table(plan_headers, plan_data, [40, 115, 235, 121]))
    flowables.append(PageBreak())

    # =========================================================================
    # APPENDIX H: PROJECT SELF-ASSESSMENT & COMPETENCY CHECKLIST
    # =========================================================================
    flowables.extend(chapter_banner("H", "Project Self-Assessment Checklist (40 Verification Points)"))

    flowables.append(p("<b>Ensure you can confidently check off all 40 verification criteria before entering your examination:</b>"))

    checklist_items = [
        "1. I can explain the core difference between single-objective shortest path and multi-objective safety routing.",
        "2. I know the exact bounding box coordinates of Nagpur configured in `tile_router.py` (21.06°N-21.23°N, 79.00°E-79.18°E).",
        "3. I can recite the 1-minute elevator pitch from memory in under 65 seconds.",
        "4. I can draw the 3-tier microservice architecture diagram (React, Spring Boot, Flask, Supabase) on a whiteboard.",
        "5. I can trace the request lifecycle from clicking 'Find Safe Route' to rendering polylines.",
        "6. I know why the ML read timeout is set to 90 seconds while other services use 15 seconds.",
        "7. I can justify the architectural decision to use both Java and Python (polyglot microservices).",
        "8. I can explain the difference between Supervised Classification and Regression.",
        "9. I can list the exact 10 features used to train the Random Forest model in `ml_model.py`.",
        "10. I can explain how `is_night`, `is_peak`, and `is_bad_weather` are derived from raw inputs.",
        "11. I can explain the mathematical mechanics of Gini Impurity and Information Gain.",
        "12. I can explain Bootstrap Aggregating (Bagging) and feature subspace randomness in Random Forests.",
        "13. I can transparently defend the 100% test accuracy figure without claiming perfection.",
        "14. I know why synthetic data replication (like SMOTE) was avoided on the 20-record dataset.",
        "15. I can explain the difference between Dijkstra's algorithm and A* search.",
        "16. I can write the A* evaluation formula $f(n) = g(n) + h(n)$ and define each term.",
        "17. I can prove why Haversine straight-line distance is an admissible heuristic.",
        "18. I can write the complete Safety-Weighted A* traversal cost formula.",
        "19. I know what the 500-point risk penalty represents in terms of driver detour tolerance.",
        "20. I can list the six sub-factors comprising the static edge risk score and their weights.",
        "21. I can explain why unlit roads (`lit=no`) receive a risk score of 0.70 while lit roads receive 0.10.",
        "22. I can explain how traffic congestion is normalized: $1.0 - (v_{\\text{current}} / v_{\\text{free\\_flow}})$.",
        "23. I can explain why Nagpur's road network was split into 16 tiles (Render 512MB RAM OOM resolution).",
        "24. I know why adjacent GraphML tiles have a 0.005-degree (~500m) boundary overlap.",
        "25. I can explain how SciPy KD-Trees achieve $\\mathcal{O}(\\log B)$ blackspot range queries.",
        "26. I can explain the 250-meter linear distance decay formula for blackspot hazards.",
        "27. I can explain why BCrypt is used for password hashing and how salt rounds prevent rainbow table attacks.",
        "28. I can explain how `JwtAuthFilter` extracts Bearer tokens and authenticates requests statelessly.",
        "29. I can explain why CSRF is disabled in Spring Security for a stateless JWT backend.",
        "30. I can describe the 3 database tables (`users`, `reported_hazards`, `accident_records`) and their foreign keys.",
        "31. I can explain the role of Supabase's transaction connection pooler in preventing connection exhaustion.",
        "32. I can explain how `App.jsx` uses state-driven navigation instead of React Router to preserve map state.",
        "33. I can list the four selectable map tile layers in `MapPage.jsx`.",
        "34. I can explain how `useRouteBlackspotAlert.js` uses vector dot products to project vehicles onto polylines.",
        "35. I can explain how the emergency public OSRM fallback mechanism guarantees navigation uptime.",
        "36. I can explain the two stages of the multi-stage Dockerfile for the Spring Boot backend.",
        "37. I know that the Python test suite contains 25 tests across 4 files, and that all 25 pass locally.",
        "38. I can explain how CORS preflight `OPTIONS` requests are handled in `SecurityConfig.java`.",
        "39. I can explain how Leaflet's 404 marker bug in Vite was resolved by overriding `_getIconUrl`.",
        "40. I can confidently answer all 10 Examiner Trap questions from Chapter 21 without hesitation."
    ]

    for item in checklist_items:
        flowables.append(p(f"☐ &nbsp; {item}"))

    return flowables
