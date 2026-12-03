"""
SafeRoute AI Study Guide - Chapters 21 & 22
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, USABLE_WIDTH, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT,
    p, bullet, num_item, h1, h2, h3, chapter_banner, callout, code_box,
    formula_box, create_table, chapter_summary_section, viva_qa
)

def get_chapters_21_22():
    flowables = []

    # =========================================================================
    # CHAPTER 21: COMPREHENSIVE VIVA & TECHNICAL INTERVIEW PREPARATION
    # =========================================================================
    flowables.extend(chapter_banner(21, "Comprehensive Viva & Technical Interview Preparation"))

    flowables.append(p(
        "This chapter is your ultimate oral defense weapon. It contains <b>124 rigorously answered questions</b> spanning 17 technical categories, "
        "crafted to address every angle of university viva examinations, external project evaluations, and technical software engineering interviews. "
        "It also provides memorizable 1-minute, 3-minute, and 5-minute presentation scripts, as well as strategies for defusing tricky examiner traps."
    ))

    # --- Presentation Scripts ---
    flowables.append(h1("1. Master Presentation Scripts for Oral Defense"))

    flowables.append(h2("A. 1-Minute Elevator Pitch (Quick Examiner Introduction)"))
    flowables.append(callout(
        "1-MINUTE VIVA ELEVATOR PITCH",
        "\"Good morning, respected examiners. My project is <b>SafeRoute AI – AI-Powered Road Accident Risk Prediction and Safe Route Recommendation System</b>. "
        "Traditional consumer navigation applications like Google Maps optimize exclusively for travel time or distance, frequently directing drivers "
        "through dangerous, accident-prone corridors. SafeRoute AI bridges this gap by introducing an AI-driven safety layer into urban navigation for Nagpur. "
        "The architecture is decoupled into a React 18 GIS interface, a Java 17 Spring Boot enterprise gateway with Supabase PostgreSQL, and a Python 3.11 "
        "Flask ML microservice. Our system trains a Random Forest classifier on historical accident data to predict risk tiers (High, Medium, Low), and deploys "
        "an augmented Safety-Weighted A* algorithm with a calibrated 500-point risk penalty to balance distance against danger. Furthermore, to overcome cloud "
        "memory limits, we engineered a lazy 16-tile GraphML spatial partitioning subsystem with LRU caching. SafeRoute AI empowers motorists to compare "
        "fastest versus safest routes, receive real-time blackspot proximity alerts, and crowdsource roadway hazards.\"",
        kind='impl'
    ))

    flowables.append(h2("B. 3-Minute Comprehensive Project Demonstration Speech"))
    flowables.append(p(
        "\"Respected examiners, road traffic collisions in India claim over 150,000 lives annually, with a disproportionate number occurring at localized "
        "accident blackspots. SafeRoute AI was engineered to transform navigation from a purely time-optimizing convenience tool into a proactive safety "
        "decision-support platform, focused specifically on the metropolitan network of Nagpur.<br/><br/>"
        "Our system is organized as a decoupled three-tier microservice architecture. On the client side, a React 18 single-page application built with Vite "
        "provides an interactive Leaflet GIS interface supporting four distinct tile layers, animated marker beacons, and real-time GPS tracking. "
        "The application gateway is built on Java 17 and Spring Boot 3.4.6, handling stateless BCrypt authentication, 24-hour JWT token validation, "
        "Spring Data JPA persistence against a cloud PostgreSQL instance on Supabase, and real-time hazard broadcasting via STOMP WebSockets.<br/><br/>"
        "The analytical core is a Python Flask microservice hosting two primary engines. First, an accident risk prediction engine utilizing a Random Forest "
        "classifier trained on Nagpur's canonical blackspot dataset. It evaluates 10 features—including coordinates, peak and nocturnal time windows, "
        "encoded road classifications, and weather states—to output risk tiers and confidence scores via `predict_proba`. Second, a Safety-Weighted A* routing "
        "engine operating over an OpenStreetMap MultiDiGraph. We formulate an edge traversal cost where dynamic danger—synthesized from highway type, "
        "speed limits, lighting, surface quality, and a 250-meter KD-Tree blackspot decay perimeter—is scaled by a 500-point safety penalty.<br/><br/>"
        "A major engineering triumph of our project is the Lazy Tile Routing Subsystem. To run our system on memory-constrained cloud environments like Render "
        "without triggering Out-of-Memory crashes, we partitioned Nagpur's road network into a 4x4 grid of 16 overlapping GraphML tiles. The router loads "
        "only the corridor tiles required for a specific route on demand, keeping memory utilization under 250 MB. Motorists can compare safe versus fast "
        "routes, see transparent risk reduction metrics, receive lookahead blackspot alerts, and fall back to public OSRM if ML services are offline. "
        "Thank you, and I am now ready for your questions.\""
    ))

    flowables.append(h2("C. 5-Minute Technical Deep-Dive for Software Architects"))
    flowables.append(p(
        "Focus on system modularity, the mathematical proof of A* heuristic admissibility using Haversine distance, the polyglot separation between Java and Python, "
        "the Docker multi-stage build optimization, and the defensive design patterns (mock fallbacks, OSRM client fallback, and LRU cache eviction). Emphasize "
        "that SafeRoute AI is an academic decision-support prototype rather than an autonomous vehicular control system."
    ))

    # --- 124 VIVA QUESTIONS ---
    flowables.append(h1("2. Categorized Viva Questions & Comprehensive Answers (124 Questions)"))

    qa_sections = [
        ("Category 1: Project Overview & Problem Domain (10 Questions)", [
            ("What is the primary problem that SafeRoute AI solves?",
             "It addresses the safety blind-spot of commercial navigation systems (like Google Maps) that optimize strictly for travel time or distance, often directing motorists through historically dangerous, high-fatality accident blackspots."),
            ("Why was Nagpur selected as the geographical focus for this project?",
             "Nagpur is a rapidly growing tier-2 urban transit hub with documented accident blackspots and an accessible OpenStreetMap road graph, making it an ideal model for localized intelligent transportation systems."),
            ("What are the exact geographical bounding box coordinates for Nagpur in your system?",
             "Latitude: 21.06°N to 21.23°N; Longitude: 79.00°E to 79.18°E, configured in `MlService/tile_router.py`."),
            ("Is SafeRoute AI an autonomous vehicle system or a decision-support system?",
             "It is strictly a decision-support system. It advises human drivers by visualizing comparative risk and recommending safer paths; it does not control vehicle braking or steering."),
            ("Does SafeRoute AI guarantee zero accidents along its recommended routes?",
             "No. It minimizes statistical exposure to known historical hazard factors; it cannot prevent random driver error, mechanical failures, or unforeseen collisions."),
            ("What are the target user groups for this platform?",
             "Daily urban commuters, delivery and logistics fleet operators, municipal road safety planners, and emergency vehicle dispatchers."),
            ("What is the significance of the 20 blackspots in the canonical dataset?",
             "They represent independently documented high-collision intersections in Nagpur, serving as the empirical baseline for model training and spatial penalty annotations."),
            ("What is the primary ethical disclaimer that must accompany SafeRoute AI?",
             "That navigation suggestions are based on historical probability and that drivers must always prioritize immediate physical road conditions and legal traffic rules over software advice."),
            ("How does SafeRoute AI support community engagement?",
             "Authenticated drivers can crowdsource local road hazards (potholes, flooding, accidents) which are broadcast to other users in real time."),
            ("What is the role of the system administrator in SafeRoute AI?",
             "Administrators govern platform integrity by reviewing and resolving reported hazards, managing user accounts, and curating official blackspot records.")
        ]),

        ("Category 2: System Architecture & Inter-Service Flows (8 Questions)", [
            ("Describe the 3-tier microservice architecture of SafeRoute AI.",
             "1. Presentation Tier: React 18 SPA with Leaflet GIS. 2. Gateway/Backend Tier: Java 17 Spring Boot managing security, persistence, and proxying. 3. Intelligence Tier: Python 3.11 Flask running Random Forest and A* routing."),
            ("Why did you decouple the backend into Java Spring Boot and Python Flask?",
             "To leverage the best tools for each domain: Python has the superior scientific ecosystem for geospatial graphs and ML, while Java Spring Boot provides enterprise-grade type safety, security, and transaction management."),
            ("How does the React frontend communicate with the backend services in development?",
             "Vite dev server runs on port 5173 and uses proxy rules to forward `/api` requests to Spring Boot (port 8080) and `/ml` requests to Flask (port 5001), avoiding browser CORS issues locally."),
            ("How do services communicate in the production cloud deployment?",
             "React on Vercel makes cross-origin HTTPS calls to Spring Boot on Render. Spring Boot proxies ML calls to Flask on Render over an internal network or HTTPS URL, while connecting to Supabase PostgreSQL via JDBC SSL."),
            ("Trace the complete request flow when a user clicks 'Find Safe Route'.",
             "React dispatches POST /api/safe-route -> Spring Boot RoutingController validates JWT -> calls MlService.java -> issues POST /safe-route to Flask via mlRestTemplate -> Flask tile_router snaps nodes and runs A* -> returns JSON route -> Spring proxies to React -> Leaflet draws polylines."),
            ("What is the purpose of the public OSRM fallback mechanism?",
             "If the Python ML service is offline or times out (after 90s), React catches the error and queries public OSRM to provide a basic driving route, ensuring zero total service outage for navigation."),
            ("What timeout values are configured for the Spring Boot to ML service communication?",
             "A connect timeout of 10 seconds and an extended read timeout of 90 seconds, configured in `AppConfig.java` on the `mlRestTemplate` bean."),
            ("How does Spring Boot handle CORS in production?",
             "Via `AppConfig.corsConfigurationSource()`, which reads allowed origins from `app.cors.allowed-origins` and permits headers like Authorization, Content-Type, and credentials.")
        ]),

        ("Category 3: Machine Learning Fundamentals (8 Questions)", [
            ("Explain the difference between Supervised and Unsupervised Learning.",
             "Supervised learning trains on input features paired with known ground-truth labels (like SafeRoute's risk categories). Unsupervised learning identifies hidden patterns in unlabeled data (like clustering)."),
            ("Why is accident risk prediction formulated as classification rather than regression?",
             "Categorical classes (High, Medium, Low) provide actionable, discrete decision thresholds for routing penalties, whereas continuous decimal predictions create false mathematical precision on small datasets."),
            ("What is the purpose of a stratified train-test split?",
             "It ensures that the percentage of each target class (High, Medium, Low) is preserved identically across both training and testing subsets, preventing class imbalance distortion."),
            ("What is the difference between Label Encoding and One-Hot Encoding?",
             "Label Encoding converts categories into ordinal integers (0, 1, 2). One-Hot Encoding creates binary columns for each category. Label Encoding was chosen here to maintain fixed 10-dimensional feature vectors."),
            ("Define Precision and Recall in the context of road safety.",
             "Precision is the proportion of predicted high-risk zones that were truly hazardous. Recall is the proportion of all actual hazardous zones that the model successfully identified."),
            ("What is the F1-Score and why is it preferred over simple accuracy on imbalanced data?",
             "F1-Score is the harmonic mean of precision and recall. It penalizes extreme imbalances, ensuring that high accuracy is not achieved simply by predicting the majority class."),
            ("What is the Bias-Variance tradeoff?",
             "Bias is error from overly simplistic assumptions (underfitting). Variance is error from hypersensitivity to training noise (overfitting). Random Forests minimize variance by averaging multiple de-correlated trees."),
            ("What is data leakage and how was it avoided in your project?",
             "Data leakage occurs when test data influences training. It was avoided by strictly cleaning duplicates prior to splitting and performing stratified holdout evaluation without synthetic data replication.")
        ]),

        ("Category 4: Random Forest Algorithm & Model Training (10 Questions)", [
            ("How does a Decision Tree split a node?",
             "By evaluating all features and threshold values, selecting the split that minimizes Gini Impurity or maximizes Information Gain."),
            ("Write the mathematical formula for Gini Impurity.",
             "I_G(p) = 1 - sum(p_i^2) for i = 1 to C classes."),
            ("What are the two key mechanisms that make Random Forest an ensemble algorithm?",
             "1. Bootstrap Aggregating (Bagging): Training trees on random samples drawn with replacement. 2. Random Feature Subspaces: Restricting node splits to a random subset of features."),
            ("What hyperparameters were configured in your `RandomForestClassifier`?",
             "n_estimators=100, max_depth=10, min_samples_split=5, min_samples_leaf=2, class_weight='balanced', random_state=42, n_jobs=-1."),
            ("What is the role of `class_weight='balanced'`?",
             "It automatically adjusts weights inversely proportional to class frequencies, preventing the model from biasing toward the majority class."),
            ("List the exact 10 features used by the SafeRoute AI risk model.",
             "latitude, longitude, time_of_day, weather_enc, road_enc, density_enc, accident_count, is_night, is_peak, is_bad_weather."),
            ("How are the boolean flags `is_night`, `is_peak`, and `is_bad_weather` derived?",
             "is_night = (hour >= 20 or hour <= 5); is_peak = (8..10 or 17..20); is_bad_weather = weather in ['Rain', 'Fog', 'Haze']."),
            ("Why does `model_metadata.json` report an accuracy of 1.0 (100%)?",
             "It was evaluated on a 5-record holdout test split (25% of 20 records). It proves pipeline correctness on the prototype dataset, but is an exploratory figure, not proof of production-grade accuracy."),
            ("Why did you avoid synthetic oversampling (like SMOTE) on the 20-record dataset?",
             "On a 20-row dataset, generating synthetic variants causes severe data leakage between train and test splits, producing artificially inflated and scientifically invalid accuracy figures."),
            ("How does the model output confidence during real-time inference?",
             "It invokes `predict_proba()`, extracts the maximum probability among the 3 classes, and reports it as the confidence percentage.")
        ]),

        ("Category 5: Graph Theory & Routing Fundamentals (8 Questions)", [
            ("How is a road network modeled in OpenStreetMap and NetworkX?",
             "As a MultiDiGraph where intersections are nodes (with lat/lon) and street segments are directed edges (with length, highway type, speed, etc.)."),
            ("What is the difference between a directed graph and an undirected graph?",
             "Directed graphs have edges with an assigned direction (essential for one-way streets). Undirected graphs allow bidirectional traversal across all edges."),
            ("How does Dijkstra's algorithm work?",
             "It explores nodes in order of their accumulated path cost g(n) from the start using a priority queue, expanding radially until the destination is popped."),
            ("How does A* improve upon Dijkstra's search efficiency?",
             "A* adds an admissible heuristic h(n) estimating the distance to the goal, evaluating nodes via f(n) = g(n) + h(n), focusing the search toward the destination."),
            ("What is meant by an 'admissible' heuristic in A*?",
             "A heuristic that never overestimates the true remaining cost to the goal (h(n) <= h*(n))."),
            ("Why is Haversine distance used as the heuristic for road routing?",
             "Because great-circle physical distance is the absolute shortest possible distance between two coordinates on Earth; actual roads can never be shorter, guaranteeing admissibility."),
            ("What is the formula for the Haversine distance?",
             "d = 2 R arcsin(sqrt(sin^2(dlat/2) + cos(lat1)cos(lat2)sin^2(dlon/2))), where R = 6,371,000 meters."),
            ("What is the time complexity of A* search?",
             "In the worst case, O(|E| + |V| log |V|), but with a good heuristic, it converges in near-linear time along the goal corridor.")
        ]),

        ("Category 6: Safety-Weighted A* Algorithm & Cost Model (10 Questions)", [
            ("Why is the shortest path often not the safest path?",
             "The shortest path may direct vehicles through high-speed highways, unlit roads, or accident blackspots to save a negligible distance."),
            ("State the complete formula for the dynamic edge traversal cost in SafeRoute AI.",
             "w(u, v) = length_m * (1.0 + 1.5 * congestion) + dynamic_risk * risk_penalty."),
            ("What value is assigned to `risk_penalty` for the Safe Route versus Fast Route?",
             "risk_penalty = 500 for the Safe Route; risk_penalty = 0 for the Fast Route."),
            ("What does the 500-point risk penalty represent in real-world driving?",
             "It represents that a driver is willing to travel up to 500 meters of extra detour distance to avoid a maximum-risk road segment (risk = 1.0)."),
            ("What six infrastructural sub-factors comprise the static edge risk score?",
             "Highway type (20%), Speed limit (20%), Street lighting (15%), Surface type (15%), Junction geometry (10%), and Blackspot proximity (20%)."),
            ("What risk scores are assigned to lit versus unlit roads?",
             "lit='yes' is assigned 0.10; lit='no' or empty is assigned 0.70; unverified is assigned 0.40."),
            ("How is speed limit risk normalized?",
             "min(speed / 120.0, 1.0), with a default fallback of 0.35."),
            ("How does weather and congestion dynamically modulate edge risk?",
             "dynamic_risk = min(1.0, static_risk + 0.25 * weather_risk + 0.20 * congestion)."),
            ("Explain the worked comparison between a 1,000m risky route and a 1,150m safe route.",
             "Risky route (risk 0.8): Cost = 1000 + 0.8*500 = 1400. Safe route (risk 0.2): Cost = 1150 + 0.2*500 = 1250. Safe Route algorithm chooses the 1,150m route because 1250 < 1400."),
            ("How does SafeRoute AI guarantee that A* remains optimal despite the risk penalty?",
             "The risk penalty is embedded strictly in edge weights g(n), while the heuristic h(n) remains pure Haversine distance, ensuring h(n) <= g(n) is never violated.")
        ]),

        ("Category 7: Lazy Tile Routing Subsystem (6 Questions)", [
            ("What exact problem prompted the creation of the lazy tile routing subsystem?",
             "Loading the complete Nagpur GraphML file into NetworkX consumed >450MB of RAM, causing Out-of-Memory SIGKILL errors on Render's 512MB RAM tier."),
            ("How many tiles is the Nagpur road network divided into?",
             "16 tiles, organized in a 4x4 grid (tile_00_00 to tile_03_03)."),
            ("Why is there a 0.005-degree overlap between adjacent tiles?",
             "To ensure road segments traversing tile boundaries maintain continuous connectivity without creating artificial dead ends."),
            ("When are the tile files generated?",
             "During Docker image build via `build_tiles_from_graphml.py --overwrite`, ensuring zero runtime generation overhead."),
            ("What is the role of LRU caching in `tile_router.py`?",
             "It retains at most 1 temporary source tile in memory (`MAX_TILES=1`), immediately evicting unused subgraphs to keep memory under 250MB."),
            ("What is the maximum number of tiles loaded for a single route corridor?",
             "Capped at `MAX_ROUTE_TILES = 8` to bound memory consumption on small cloud servers.")
        ]),

        ("Category 8: Blackspot Detection & Spatial Indexing (6 Questions)", [
            ("What data structure accelerates blackspot proximity lookups?",
             "A 2-Dimensional KD-Tree (`scipy.spatial.cKDTree`)."),
            ("What is the time complexity of querying blackspots with a KD-Tree versus a linear scan?",
             "O(log B) for KD-Tree versus O(B) for linear scanning, where B is the number of blackspot records."),
            ("What is the maximum influence radius of an accident blackspot in SafeRoute AI?",
             "250 meters (`BLACKSPOT_RADIUS_M = 250`)."),
            ("How does blackspot risk decay with distance?",
             "Linearly: score_decayed = score_base * (1.0 - distance / 250), reaching 0 at 250 meters."),
            ("How are blackspots visualized on the React Leaflet map?",
             "As pulsing circular markers color-coded by severity: Red for High, Amber for Medium, and Green for Low risk."),
            ("What happens if SciPy is not installed in the environment?",
             "`_load_blackspot_tree()` catches the ImportError and gracefully falls back to a linear scan.")
        ]),

        ("Category 9: Core Java & Object-Oriented Programming (6 Questions)", [
            ("How does SafeRoute AI utilize Encapsulation?",
             "Entities like `User` and `ReportedHazard` keep fields private, exposing controlled access via Lombok getters/setters and builder patterns."),
            ("Where is Polymorphism utilized in the Java backend?",
             "In Spring Security's `SecurityFilterChain`, where diverse authentication providers and request matchers implement common interfaces."),
            ("What is the difference between an Abstract Class and an Interface in Java?",
             "Interfaces define contract specifications (like Spring Data's `UserRepository`); abstract classes can provide partial implementations and state."),
            ("How does Lombok reduce boilerplate code in SafeRoute AI?",
             "Annotations like `@Data`, `@Builder`, `@NoArgsConstructor`, and `@RequiredArgsConstructor` auto-generate getters, setters, constructors, and builders at compile time."),
            ("How is Global Exception Handling implemented in Spring Boot?",
             "Via `@RestControllerAdvice` in `GlobalExceptionHandler.java`, catching exceptions like `MethodArgumentNotValidException` and returning uniform JSON error responses."),
            ("Why is Java 17 LTS preferred over Java 8 for modern projects?",
             "Java 17 provides records, sealed classes, pattern matching, improved garbage collectors (ZGC/G1), strong encapsulation of JDK internals, and Spring Boot 3 compatibility.")
        ]),

        ("Category 10: Spring Boot & Spring Security (8 Questions)", [
            ("What is Inversion of Control (IoC) and Dependency Injection (DI)?",
             "IoC transfers object lifecycle control to the framework. DI is the pattern where Spring injects required bean dependencies into constructors automatically."),
            ("Explain the role of `SecurityConfig.java`.",
             "It defines security filter rules, enables CORS, disables CSRF for stateless JWT, and mandates `ROLE_ADMIN` on `/api/admin/**` routes."),
            ("Why is CSRF protection disabled in `SecurityConfig`?",
             "Because SafeRoute AI uses stateless Bearer JWT tokens stored in headers, making it inherently immune to Cookie-based Cross-Site Request Forgery."),
            ("How does `JwtAuthFilter` validate incoming requests?",
             "It extracts the `Authorization: Bearer <token>` header, parses username and claims via `JwtUtil`, checks expiration, and sets the `SecurityContextHolder`."),
            ("What is the role of `UserDetailsServiceImpl`?",
             "It implements Spring Security's `UserDetailsService`, loading the user from PostgreSQL via `UserRepository` and mapping their role to `GrantedAuthority`."),
            ("How are passwords protected before database storage?",
             "They are hashed using BCrypt (`PasswordEncoder.encode()`) with 10 salt rounds; plaintext passwords are never stored."),
            ("What is the purpose of `@RequiredArgsConstructor` in controllers?",
             "It generates a constructor for all `final` fields, enabling clean constructor-based dependency injection without `@Autowired`."),
            ("How does Spring Boot broadcast real-time events over WebSockets?",
             "Via `SimpMessagingTemplate.convertAndSend(\"/topic/hazards\", dto)` when a new hazard is reported.")
        ]),

        ("Category 11: Python & Flask Microservice (6 Questions)", [
            ("What is WSGI and why is Gunicorn used with Flask in production?",
             "WSGI is the standard specification for Python web servers. Gunicorn is a production-grade WSGI server that handles concurrent worker threads and process management."),
            ("Why does `ml_service.py` use `flask_cors.CORS`?",
             "To permit cross-origin requests from the Vercel-deployed React frontend to the Flask microservice."),
            ("What happens during `load_model()` in `ml_service.py`?",
             "Joblib loads `model.pkl` and the four encoder files (`le_weather.pkl`, `le_road.pkl`, `le_density.pkl`, `le_risk.pkl`) into memory."),
            ("What does Flask's `/health` endpoint return when the system is fully operational?",
             "`{\"status\": \"ok\", \"model_loaded\": true, \"routing_ready\": true, \"tile_info\": {\"tiles_available\": true, \"valid_tiles\": 16}}`."),
            ("How does `ml_service.py` prevent crashes when unseen categorical values arrive?",
             "It catches `ValueError` in label encoders and defaults to the baseline category (e.g. Clear weather, Low traffic)."),
            ("What is the purpose of `patch_ml_service.py` in the root directory?",
             "It is an administrative utility script used to patch and align route handlers between backend versions.")
        ]),

        ("Category 12: React Frontend & State Architecture (8 Questions)", [
            ("Why did you choose React 18 and Vite for SafeRoute AI?",
             "React 18 offers component modularity and smooth state updates; Vite provides lightning-fast bundling, Hot Module Replacement, and optimized production builds."),
            ("How does `App.jsx` switch views without React Router?",
             "Via a state-driven `activePage` variable and a `pageMap` lookup dictionary, preserving in-memory map state across view transitions."),
            ("What is stored in `AuthContext.jsx`?",
             "Global user object, JWT token, and functions for login, register, and logout, synced with browser `localStorage`."),
            ("How does `NavigatePage.jsx` display autocomplete search suggestions?",
             "It calls the geocoding proxy endpoint as the user types, fetching address names and coordinates from Komoot Photon."),
            ("What is the function of `useProximityAlerts.js`?",
             "It monitors the driver's GPS location and computes Haversine distances to active hazards, filtering those within 500 meters."),
            ("How does `useRouteBlackspotAlert.js` differ from simple proximity detection?",
             "It projects driver and blackspot coordinates onto the route polyline, verifying that the blackspot is strictly ahead along the path within 500m."),
            ("What does `ProximityAlertBanner.jsx` display to the user?",
             "A prominent top alert card detailing the hazard type, risk tier, countdown distance in meters, and a dismiss button."),
            ("How are charts rendered on `RiskAnalysisPage.jsx`?",
             "Using the `recharts` library, rendering BarCharts and PieCharts from blackspot distributions with CSV download options.")
        ]),

        ("Category 13: Leaflet & Geospatial Visualization (6 Questions)", [
            ("What is the Web Mercator projection (EPSG:3857)?",
             "The standard projected 2D coordinate system used by web maps that maps spherical coordinates to a flat square display."),
            ("What are the four basemap tile providers available in `MapPage.jsx`?",
             "OpenStreetMap Standard, CartoDB Positron (Light), CartoDB Dark Matter (Night), and Esri World Imagery (Satellite)."),
            ("How are Safe and Fast routes differentiated visually on the map?",
             "Safe route is rendered as a solid emerald/blue polyline; Fast route is rendered as a dashed amber/gray polyline."),
            ("What is `L.divIcon()` and where is it used?",
             "A Leaflet class for custom HTML/CSS markers; used to create pulsing animated radar pins for live GPS locations and blackspots."),
            ("How did you fix Leaflet's missing marker icon bug in Vite production builds?",
             "By deleting `L.Icon.Default.prototype._getIconUrl` and overriding icon asset URLs with absolute CDN links from Unpkg."),
            ("What is the role of `MapContainer` and `useMap()` in React-Leaflet?",
             "`MapContainer` initializes the Leaflet DOM canvas; `useMap()` hook gives child components direct access to the Leaflet map instance for smooth panning (`flyTo`).")
        ]),

        ("Category 14: Database, SQL & Spring Data JPA (6 Questions)", [
            ("What database is used in SafeRoute AI and where is it hosted?",
             "PostgreSQL 15+ hosted on the Supabase Cloud platform in the AWS Asia Pacific South 1 (Mumbai) region."),
            ("What are the primary database tables in the schema?",
             "`users`, `reported_hazards`, and `accident_records`."),
            ("Explain the relationship between `users` and `reported_hazards`.",
             "One-to-Many: One user can submit multiple hazard reports; each hazard record holds a foreign key `reported_by_user_id` pointing to `users.id`."),
            ("Why is `FetchType.LAZY` used on `@ManyToOne` and `@OneToMany` relationships?",
             "To prevent loading associated records into memory automatically, avoiding severe performance degradation (the N+1 query problem)."),
            ("What is the purpose of `spring.jpa.hibernate.ddl-auto=update`?",
             "It instructs Hibernate to automatically update the PostgreSQL database schema to match any changes in Java entity class annotations."),
            ("Write a sample SQL query to retrieve active hazards in a bounding box.",
             "`SELECT * FROM reported_hazards WHERE status = 'ACTIVE' AND latitude BETWEEN :minLat AND :maxLat AND longitude BETWEEN :minLon AND :maxLon;`")
        ]),

        ("Category 15: REST APIs & Inter-Service Flows (6 Questions)", [
            ("What is the difference between GET, POST, PUT, and DELETE?",
             "GET retrieves data; POST creates new resources or submits complex queries; PUT updates existing resources idempotently; DELETE removes resources."),
            ("What HTTP status code is returned when a JWT token is expired or invalid?",
             "HTTP 401 Unauthorized."),
            ("What HTTP status code is returned when a non-admin tries to call `/api/admin/stats`?",
             "HTTP 403 Forbidden."),
            ("What is the request body format expected by `/api/safe-route`?",
             "`{\"origin\": {\"lat\": float, \"lng\": float}, \"destination\": {\"lat\": float, \"lng\": float}}`."),
            ("How does `MlProxyController.java` simplify client-side calls in Spring Boot?",
             "It acts as a secure, authenticated bridge exposing `/api/ml/health`, `/api/ml/blackspots`, and `/api/ml/geocode` so the frontend doesn't need to communicate with Flask directly in production."),
            ("What is an idempotent API?",
             "An API endpoint that produces the exact same server state regardless of whether it is called once or multiple times consecutively (e.g. PUT /api/hazards/{id}/resolve).")
        ]),

        ("Category 16: Software Testing & Quality Assurance (6 Questions)", [
            ("What testing framework is used in the Java backend?",
             "JUnit 5, combined with MockMvc for controller integration tests and MockRestServiceServer for ML client tests."),
            ("What database is used during backend integration tests?",
             "An in-memory H2 database running in PostgreSQL compatibility mode (`MODE=PostgreSQL`)."),
            ("How many automated tests are implemented in Python and what tool runs them?",
             "25 automated tests implemented across 4 test files, executed via `pytest`."),
            ("What does `test_tile_router.py` verify?",
             "It validates tile bounding box calculations, coordinate-to-tile snapping, LRU caching eviction, and multi-tile corridor graph assembly."),
            ("How does `blackspots.test.js` verify frontend resilience?",
             "It uses the Node.js test runner to ensure malformed or wrapped API responses from Flask are parsed and validated strictly."),
            ("What is the difference between Unit Testing and Integration Testing?",
             "Unit testing isolates a single function/class using mocks. Integration testing tests multiple collaborating components together (e.g., Spring Security + Controller + Database).")
        ]),

        ("Category 17: DevOps, Docker & Cloud Deployment (6 Questions)", [
            ("Explain the multi-stage Docker build used for the Spring Boot backend.",
             "Stage 1 uses `maven:3.9-eclipse-temurin-17` to compile the JAR; Stage 2 copies only `app.jar` into a lightweight `eclipse-temurin:17-jre` image, discarding Maven to minimize container size."),
            ("Why are GraphML tiles pre-generated during Docker build in `MlService/Dockerfile`?",
             "To avoid spending runtime memory and CPU generating tiles during container startup on Render's 512MB RAM free instances."),
            ("What environment variable binds the dynamic HTTP port on Render?",
             "The `${PORT}` environment variable, mapped via `ENTRYPOINT [\"sh\", \"-c\", \"java -Dserver.port=${PORT:-8080} -jar app.jar\"]`."),
            ("How are environment variables and secrets protected in this project?",
             "They are injected at runtime via Render and Vercel dashboard environment settings; `.gitignore` strictly prevents `.env` files from being committed."),
            ("What cloud platforms host each component of SafeRoute AI?",
             "Vercel hosts the static React SPA; Render hosts the Dockerized Spring Boot and Flask microservices; Supabase hosts managed PostgreSQL."),
            ("What is the purpose of pinning linear algebra threads (`OMP_NUM_THREADS=1`) in Docker?",
             "To prevent NumPy, SciPy, and OpenBLAS from spawning multiple threads that would collectively exceed the host container's RAM limit.")
        ])
    ]

    q_counter = 1
    for cat_title, q_list in qa_sections:
        flowables.append(h2(cat_title))
        for q, a in q_list:
            flowables.extend(viva_qa(q_counter, q, a))
            q_counter += 1
        flowables.append(Spacer(1, 4))

    flowables.append(h1("3. Top 10 Trickiest Examiner Trap Questions & Defense Strategies"))
    traps = [
        ("Trap 1: 'Your ML accuracy is 100%. Did your model overfit or did you fake the results?'",
         "Acknowledge the figure immediately and explain the truth: 'The 100% accuracy is an exploratory result evaluated on a 5-record holdout split (25% of our 20 canonical blackspots). We intentionally avoided synthetic duplication (like SMOTE) because duplicating 20 records creates data leakage and false metrics. We present this as an algorithmic proof-of-concept; true production readiness requires training on thousands of police FIR records.'"),

        ("Trap 2: 'Why didn't you just write the ML and routing in Java? Why add Python?'",
         "Defend polyglot microservices: 'Python provides battle-tested scientific graph libraries like OSMnx, NetworkX, and SciPy KD-Trees that have C-optimized spatial backends. Re-implementing these in Java would mean writing thousands of lines of fragile graph theory code. Java is best at enterprise security and REST routing, while Python is best at scientific graph operations.'"),

        ("Trap 3: 'What happens if a user is in an area with no internet connection?'",
         "Explain offline limitations honestly: 'SafeRoute AI is a web-based client-server platform requiring network connectivity to stream map raster tiles and calculate server-side A* routes. However, if the ML service specifically goes down, our client-side fallback queries public OSRM. Complete offline support is a planned feature utilizing local vector map caching.'"),

        ("Trap 4: 'Is your 500-point risk penalty scientifically proven or an arbitrary guess?'",
         "Explain the calibration logic: 'The 500-point penalty is a calibrated exchange rate. It mathematically signifies that a driver is willing to travel up to 500 meters of detour distance to avoid a theoretical 100% maximum-risk road segment. It can be tuned by administrators or individualized based on driver preference (e.g. 200 for aggressive drivers, 1000 for cautious drivers).'"),

        ("Trap 5: 'Why did you use Leaflet instead of Google Maps API?'",
         "Highlight open-source autonomy and cost: 'Leaflet is open-source, lightweight, and does not require commercial credit-card billing accounts. It natively supports OpenStreetMap raster tiles, CartoDB dark mode, custom animated CSS markers, and multiple tile layers without vendor lock-in.'"),

        ("Trap 6: 'Your dataset has only 20 records. How can you claim this is AI?'",
         "Distinguish AI methodology from dataset scale: 'The AI methodology—multi-factor feature engineering, label encoding, ensemble bootstrap aggregation, soft-voting inference, and dynamic graph cost augmentation—is fully implemented and functional. The 20 records prove architectural feasibility. In software engineering, architectural correctness precedes data volume scaling.'"),

        ("Trap 7: 'Why is your A* heuristic pure Haversine distance if the edge weight includes a 500-point risk penalty?'",
         "This is an algorithmic trap! Defend heuristic admissibility: 'If we included risk penalties in the heuristic function h(n), h(n) could easily overestimate the true cost to the goal, violating admissibility and causing A* to miss the optimal path. By keeping h(n) strictly as Haversine distance, h(n) <= true cost is mathematically guaranteed, preserving A* optimality.'"),

        ("Trap 8: 'How do you prevent malicious users from spamming fake hazard reports?'",
         "Explain current security and future moderation: 'Currently, hazard reporting requires authentication via BCrypt and JWT, so every hazard is tied to an accountable `User` entity. Administrators can moderate and resolve hazards. For future scope, we have planned a reputation-score algorithm where hazards require multiple upvotes from proximate drivers before appearing on global maps.'"),

        ("Trap 9: 'What happens when two adjacent GraphML tiles meet at a boundary?'",
         "Explain the 0.005-degree overlap: 'We designed an intentional 0.005-degree (~500m) boundary overlap between adjacent tiles. Any street segment that crosses a border is captured in both adjacent GraphML files with identical node IDs, ensuring that NetworkX connects the subgraphs seamlessly without disjoint edges.'"),

        ("Trap 10: 'Why are JWT tokens stored in localStorage if that is vulnerable to XSS?'",
         "Acknowledge the security trade-off: 'In Single-Page Applications without a dedicated backend-for-frontend (BFF) cookie domain, `localStorage` provides simple session persistence across browser tabs. In a high-security banking environment, HTTP-only secure cookies with CSRF tokens are preferred. For SafeRoute AI, XSS risk is mitigated by React's automatic HTML entity escaping.'")
    ]

    for t_num, (q, a) in enumerate(traps, 1):
        flowables.append(h2(f"Trap {t_num}: {q}"))
        flowables.append(p(f"<b>Examiner Motivation:</b> Testing whether you understand the fundamental trade-offs and limitations of your system."))
        flowables.append(p(f"<b>Recommended Defense:</b> {a}"))
        flowables.append(Spacer(1, 4))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 21 provided a comprehensive viva defense arsenal. We supplied 124 fully answered questions across 17 technical categories, "
        "structured 1-minute, 3-minute, and 5-minute presentation scripts, and formulated robust answers to the top 10 examiner trap questions.",
        [
            ["Oral Defense", "An academic examination where students verbally present, explain, and defend their software engineering choices."],
            ["Elevator Pitch", "A concise, compelling 60-second summary explaining a project's core value proposition and technical architecture."],
            ["Examiner Trap", "A provocative examination question designed to test whether a student understands real-world system limitations."],
            ["Polyglot Architecture", "Selecting different programming languages across microservices based on specific domain strengths."],
            ["Defensive Engineering", "Anticipating failure modes (timeouts, missing data, OOM) and implementing graceful fallbacks."]
        ],
        [
            "Be transparent about exploratory dataset scale (20 records) while emphasizing complete algorithmic implementation.",
            "Reiterate that Haversine distance keeps the A* heuristic strictly admissible despite the 500-point risk penalty.",
            "Explain that the lazy 16-tile architecture was engineered specifically to conquer cloud 512MB RAM ceilings.",
            "Memorize the 1-minute and 3-minute presentation scripts to deliver confident, authoritative opening remarks."
        ],
        [
            "Practice delivering the 1-minute elevator pitch aloud with a stopwatch. Does it finish within 65 seconds?",
            "How would you explain the difference between static edge risk and dynamic risk to an examiner in under 30 seconds?",
            "What is your immediate response if an examiner asks why you didn't use Deep Learning (Neural Networks)?",
            "Why is Random Forest better than Deep Learning for small tabular tabular datasets with 20 to 1,000 records?",
            "How will you demonstrate the OSRM fallback mechanism live during your project presentation?"
        ],
        [
            "Review questions 1 through 10 in Category 6 (Safety-Weighted A*)—these represent the core intellectual property of your project.",
            "Review Category 7 (Lazy Tile Routing)—examiners love hearing about real-world cloud memory optimizations.",
            "Review Category 10 (Spring Boot & JWT)—common technical interview questions for full-stack developer roles.",
            "Be prepared to open `risk_router.py` line 125 to show examiners the exact static risk scoring formula."
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 22: SOURCE CODE DIRECTORY GUIDE
    # =========================================================================
    flowables.extend(chapter_banner(22, "Source Code Directory Guide & Prioritized Study Plan"))

    flowables.append(p(
        "This chapter provides an exhaustive architectural directory breakdown of the entire SafeRoute AI codebase. "
        "It details the purpose and responsibilities of every major folder and file, and outlines a prioritized study order "
        "to master the implementation systematically."
    ))

    flowables.append(h1("1. Full Project Directory Tree"))
    tree_text = (
        "project/\n"
        "├── Dockerfile                                 # Multi-stage Docker build for Spring Boot backend\n"
        "├── pom.xml                                    # Maven configuration & Java dependencies (Spring Boot 3.4.6)\n"
        "├── README.md                                  # Local development setup & execution guide\n"
        "├── SafeRoute_AI_Complete_Project_Guide.md     # Architectural source of truth document\n"
        "│\n"
        "├── MlService/                                 # PYTHON MACHINE LEARNING & ROUTING MICROSERVICE\n"
        "│   ├── Dockerfile                             # Python 3.11-slim container with pre-tile generation\n"
        "│   ├── requirements.txt                       # Python dependencies (Flask, scikit-learn, NetworkX, OSMnx)\n"
        "│   ├── ml_service.py                          # Flask application entry point & REST endpoints (Port 5001)\n"
        "│   ├── ml_model.py                            # Model training script: cleans data, trains Random Forest\n"
        "│   ├── risk_router.py                         # Monolithic A* safety-weighted routing engine\n"
        "│   ├── tile_router.py                         # 16-tile lazy GraphML routing engine with LRU cache\n"
        "│   ├── build_tiles_from_graphml.py            # XML streaming partitioner: generates 16 tiles\n"
        "│   ├── download_nagpur_graph.py               # OSMnx script to download Nagpur road network\n"
        "│   ├── nagpur_accident_dataset.csv            # Canonical dataset: 20 verified blackspots\n"
        "│   ├── nagpur_accident_training_data.csv      # Cleaned training dataset\n"
        "│   ├── model.pkl                              # Serialized Random Forest model binary\n"
        "│   ├── le_weather.pkl, le_road.pkl...         # Serialized LabelEncoder binaries\n"
        "│   ├── model_metadata.json                    # Accuracy metrics & feature schema\n"
        "│   ├── test_ml_service.py                     # Pytest suite for Flask endpoints\n"
        "│   ├── test_risk_router.py                    # Pytest suite for A* routing & KD-Trees\n"
        "│   ├── test_tile_router.py                    # Pytest suite for lazy tile partitioning\n"
        "│   └── data/\n"
        "│       ├── nagpur_road_network.graphml        # Full unpartitioned Nagpur GraphML file\n"
        "│       └── tiles/                             # 16 generated GraphML tile files + tile_manifest.json\n"
        "│\n"
        "├── src/main/java/com/saferoute/project/       # JAVA SPRING BOOT ENTERPRISE BACKEND\n"
        "│   ├── ProjectApplication.java                # Spring Boot bootstrap entry point\n"
        "│   ├── config/\n"
        "│   │   ├── AppConfig.java                     # RestTemplate beans (mlRestTemplate 90s timeout) & CORS\n"
        "│   │   ├── SecurityConfig.java                # Spring Security filter chain & role-based route rules\n"
        "│   │   ├── WebSocketConfig.java               # STOMP message broker configuration (/topic/hazards)\n"
        "│   │   └── GlobalExceptionHandler.java        # Centralized REST API exception mapping\n"
        "│   ├── controller/\n"
        "│   │   ├── AuthController.java                # POST /api/auth/register, /login, /init-admin\n"
        "│   │   ├── HazardController.java              # GET, POST, PUT /api/hazards\n"
        "│   │   ├── RoutingController.java             # POST /api/safe-route (proxies to ML service)\n"
        "│   │   ├── PredictionController.java          # POST /api/predict-risk (proxies to ML service)\n"
        "│   │   ├── AdminController.java               # /api/admin/** (stats, users, blackspots, hazards)\n"
        "│   │   ├── MlProxyController.java             # /api/ml/** (health, blackspots, geocode)\n"
        "│   │   └── ProxyController.java               # /api/weather, /api/traffic (external proxies)\n"
        "│   ├── service/\n"
        "│   │   ├── AuthService.java                   # User registration, BCrypt password hashing, JWT issue\n"
        "│   │   ├── HazardService.java                 # Hazard CRUD & WebSocket STOMP broadcasting\n"
        "│   │   ├── MlService.java                     # HTTP bridge to Python Flask microservice\n"
        "│   │   ├── WeatherService.java                # OpenWeatherMap client with mock fallback\n"
        "│   │   └── TrafficService.java                # TomTom Flow client with mock fallback\n"
        "│   ├── repository/\n"
        "│   │   ├── UserRepository.java                # Spring Data JPA queries for User entity\n"
        "│   │   ├── HazardRepository.java              # Bounding box & status queries for ReportedHazard\n"
        "│   │   └── AccidentRecordRepository.java      # Severity aggregation queries for AccidentRecord\n"
        "│   ├── model/\n"
        "│   │   ├── User.java                          # JPA Entity: users table\n"
        "│   │   ├── ReportedHazard.java                # JPA Entity: reported_hazards table\n"
        "│   │   └── AccidentRecord.java                # JPA Entity: accident_records table\n"
        "│   ├── security/\n"
        "│   │   ├── JwtAuthFilter.java                 # OncePerRequestFilter: validates Bearer tokens\n"
        "│   │   ├── JwtUtil.java                       # JJWT generator, parser, and claim extractor\n"
        "│   │   └── UserDetailsServiceImpl.java        # Bridges JPA User to Spring Security UserDetails\n"
        "│   └── dto/                                   # Data Transfer Objects (LoginRequest, RouteResponse...)\n"
        "│\n"
        "└── saferoute-ui/                              # REACT 18 FRONTEND SPA (VITE 5)\n"
        "    ├── package.json                           # NPM dependencies (React 18, Leaflet, Lucide, Recharts)\n"
        "    ├── vite.config.js                         # Vite build configuration & development proxies\n"
        "    └── src/\n"
        "        ├── main.jsx                           # React DOM mount entry point\n"
        "        ├── App.jsx                            # State-driven page navigation & role guards\n"
        "        ├── context/AuthContext.jsx            # Global auth state, login/logout, localStorage sync\n"
        "        ├── services/api.js                    # Unified HTTP client, timeout handler, OSRM fallback\n"
        "        ├── components/\n"
        "        │   ├── MainLayout.jsx                 # App shell: header, navigation tabs, user badge\n"
        "        │   ├── ReportHazardModal.jsx          # Interactive hazard submission modal form\n"
        "        │   └── ProximityAlertBanner.jsx       # Floating lookahead hazard warning banner\n"
        "        ├── hooks/\n"
        "        │   ├── useProximityAlerts.js          # Haversine proximity detection hook (500m radius)\n"
        "        │   └── useRouteBlackspotAlert.js      # Vector polyline projection lookahead alert hook\n"
        "        └── pages/\n"
        "            ├── LoginPage.jsx, RegisterPage.jsx# User authentication forms\n"
        "            ├── MapPage.jsx                    # Interactive blackspot map & tile layer switcher\n"
        "            ├── NavigatePage.jsx               # Route search, dual polylines, live GPS navigation\n"
        "            ├── RiskAnalysisPage.jsx           # Statistical charts (Recharts) & CSV export\n"
        "            └── AdminPage.jsx                  # Administrative dashboard: stats, user & hazard CRUD"
    )
    flowables.append(code_box(tree_text, language="text"))

    flowables.append(h1("2. Prioritized 3-Phase Study Plan for Code Review"))
    flowables.append(p(
        "To master this project efficiently, study the codebase in three sequential phases:"
    ))

    flowables.append(h2("Phase 1: The Core Algorithmic & ML Engine (Study First)"))
    flowables.append(p(
        "1. `MlService/risk_router.py`: Study lines 25–170 to master the static edge risk formulas, KD-Tree blackspot indexing, and the 500-point A* weight function.<br/>"
        "2. `MlService/ml_model.py`: Inspect the data cleaning pipeline, label encoding, feature engineering (`is_night`, `is_peak`), and Random Forest training.<br/>"
        "3. `MlService/tile_router.py`: Understand how the 4x4 grid partitions Nagpur and how LRU caching keeps memory under 250MB."
    ))

    flowables.append(h2("Phase 2: Enterprise Backend & Security Gateway (Study Second)"))
    flowables.append(p(
        "1. `SecurityConfig.java` & `JwtAuthFilter.java`: Trace how Bearer JWTs are intercepted, verified, and bound to `SecurityContextHolder`.<br/>"
        "2. `AppConfig.java`: Review the `mlRestTemplate` bean and understand why its read timeout is set to 90 seconds.<br/>"
        "3. `MlService.java`: Trace how Spring Boot forwards route requests to Python Flask and validates readiness."
    ))

    flowables.append(h2("Phase 3: Geospatial Frontend & Navigation UX (Study Third)"))
    flowables.append(p(
        "1. `saferoute-ui/src/services/api.js`: Study the `request()` helper and the `getOsrmRoute()` emergency fallback.<br/>"
        "2. `NavigatePage.jsx`: Trace how origin and destination coordinates are selected, how dual polylines render, and how GPS navigation is tracked.<br/>"
        "3. `useRouteBlackspotAlert.js`: Understand how driver coordinates and blackspots are projected onto route polylines."
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 22 mapped the complete source code hierarchy of SafeRoute AI. We documented every directory and source file across Python, Java, "
        "and React, and formulated a prioritized 3-phase study roadmap to guide systematic codebase mastery.",
        [
            ["Directory Hierarchy", "The structural organization of files and folders within a software codebase."],
            ["Entry Point", "The specific file and function where code execution begins (e.g. `main()`, `ProjectApplication.java`, `main.jsx`)."],
            ["Code Tracing", "The technique of manually following the path of execution through source code files step by step."],
            ["Microservice Boundary", "The network and protocol interface separating two independent services."],
            ["Source of Truth", "The authoritative code or documentation file defining the definitive state of a feature."]
        ],
        [
            "The repository is partitioned into `MlService/` (Python), `src/` (Java Spring Boot), and `saferoute-ui/` (React Vite).",
            "Core routing algorithms reside in `MlService/risk_router.py` and `tile_router.py`.",
            "Backend enterprise security and proxy coordination reside in `src/main/java/com/saferoute/project/`.",
            "Client GIS interaction and live lookahead alerts reside in `saferoute-ui/src/`."
        ],
        [
            "Which source file in the project should you open first when preparing to explain the machine learning pipeline?",
            "Where in the codebase is the emergency OSRM fallback mechanism implemented?",
            "What file contains the database connection settings and JWT expiration duration?",
            "How does `ProjectApplication.java` bootstrap the Spring Boot runtime?",
            "Why is `build_tiles_from_graphml.py` located in `MlService/` rather than the root directory?"
        ],
        [
            "What is the exact relative path to the canonical 20-row accident dataset?",
            "Which Java file defines the `@Bean(\"mlRestTemplate\")` method?",
            "Where are the React Leaflet map layer definitions declared in `MapPage.jsx`?",
            "Which Dockerfile executes `mvn clean package -DskipTests`?"
        ]
    ))
    flowables.append(PageBreak())

    return flowables
