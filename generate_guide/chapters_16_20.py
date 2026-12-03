"""
SafeRoute AI Study Guide - Chapters 16 to 20
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, USABLE_WIDTH, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT,
    p, bullet, num_item, h1, h2, h3, chapter_banner, callout, code_box,
    formula_box, create_table, chapter_summary_section
)

def get_chapters_16_20():
    flowables = []

    # =========================================================================
    # CHAPTER 16: COMPLETE FEATURE-WISE WORKING
    # =========================================================================
    flowables.extend(chapter_banner(16, "Complete Feature-Wise Working & End-to-End Execution"))

    flowables.append(p(
        "This chapter presents an exhaustive architectural and functional breakdown of all 13 major features implemented "
        "in SafeRoute AI. For each feature, we analyze its operational purpose, technologies involved, frontend flow, backend logic, "
        "database mutations, and troubleshooting steps."
    ))

    features = [
        ("Feature 1: User Registration & Secure Authentication",
         "Enables motorists to create an account, authenticate via email/password, and receive a digitally signed JWT token.",
         "React 18, BCrypt, Spring Security, JJWT, PostgreSQL.",
         "User enters name, email, password in `RegisterPage.jsx` or `LoginPage.jsx`. `services/api.js:login()` dispatches `POST /api/auth/login`.",
         "`AuthController` validates credentials; `AuthService` checks BCrypt hash; `JwtUtil` issues token with 24-hr expiry.",
         "`SELECT * FROM users WHERE email = ?` on login; `INSERT INTO users` on registration.",
         "`LoginPage.jsx`, `RegisterPage.jsx`, `AuthController.java`, `AuthService.java`, `JwtUtil.java`, `User.java`.",
         "Input: `{\"email\": \"driver@test.com\", \"password\": \"secret123\"}` -> Output: `{\"token\": \"eyJh...\", \"name\": \"Driver\"}`.",
         "Error: 'Bad credentials' (HTTP 401) if password mismatch; 'Email already in use' (HTTP 400) if duplicate email."),

        ("Feature 2: Interactive Geospatial Map & Tile Switching",
         "Provides an exploratory web map of Nagpur with interactive blackspot markers, reported hazards, and basemap styling.",
         "React-Leaflet, OpenStreetMap, CartoDB, Esri Imagery, Lucide React.",
         "`MapPage.jsx` renders `MapContainer` centered on Nagpur `[21.1458, 79.0882]`. Radio controls switch active `TileLayer`.",
         "Calls `GET /api/hazards` to display active community reports; calls `GET /api/ml/blackspots` for historical hazards.",
         "`SELECT * FROM reported_hazards WHERE status = 'ACTIVE'`.",
         "`MapPage.jsx`, `api.js`, `HazardController.java`, `ml_service.py`.",
         "Output: Interactive map with colored markers (Red: High, Amber: Medium, Green: Low).",
         "Error: Map gray tiles if tile server network is blocked; markers fail if coordinates are invalid."),

        ("Feature 3: Origin & Destination Address Geocoding",
         "Converts textual place names (e.g., 'Sitabuldi', 'Dharampeth') into precise WGS84 geographic coordinates.",
         "Komoot Photon Geocoding API, Flask geocode proxy, Spring Boot proxy.",
         "`NavigatePage.jsx` listens to input changes in search fields, displaying autocompletion dropdown suggestions.",
         "React calls `GET /api/ml/geocode?q=...`; Spring proxies to Flask's `/geocode`; Flask queries Photon.",
         "Stateless external query; no database interaction.",
         "`NavigatePage.jsx`, `api.js`, `MlProxyController.java`, `ml_service.py`.",
         "Input: `?q=Sitabuldi` -> Output: `[{\"name\": \"Sitabuldi\", \"lat\": 21.14458, \"lon\": 79.08930}]`.",
         "Error: Empty dropdown if query has no geographic match; network timeout if Photon is slow."),

        ("Feature 4: Safe Route vs. Fast Route Recommendation",
         "Computes dual driving routes: a standard shortest/fastest path versus a safety-weighted path detouring around blackspots.",
         "Python NetworkX, OSMnx, A* Algorithm, Spring Boot RoutingController, Leaflet Polylines.",
         "User selects origin and destination and clicks 'Find Safe Route'. Polylines render simultaneously.",
         "`RoutingController:getSafeRoute()` forwards request via `mlRestTemplate` to Flask `/safe-route`.",
         "Stateless spatial graph computation over pre-compiled GraphML tiles.",
         "`NavigatePage.jsx`, `RoutingController.java`, `MlService.java`, `risk_router.py`, `tile_router.py`.",
         "Input: `{\"origin\": [21.12, 79.09], \"destination\": [21.15, 79.08]}` -> Output: `{\"safeRoute\": [...], \"fastRoute\": [...], \"comparison\": {\"risk_reduction_pct\": 42.5}}`.",
         "Error: 'Could not snap coordinates to graph' if coordinates fall outside Nagpur road network bounds."),

        ("Feature 5: Emergency Public OSRM Route Fallback",
         "Guarantees that drivers always receive a drivable route even if the ML service encounters cold starts or crashes.",
         "Public OSRM Demo Server (`router.project-osrm.org`), React fetch, AbortController.",
         "If `getSafeRoute()` throws an HTTP 504, 500, or network error, `api.js` catches it and calls `getOsrmRoute()`.",
         "Completely bypasses Spring Boot and Flask during outage emergencies.",
         "None.",
         "`services/api.js`, `NavigatePage.jsx`.",
         "Input: Origin/Dest coordinates -> Output: Functional driving polyline with warning flag `isFallback: true`.",
         "Error: Fails only if browser loses internet connection entirely."),

        ("Feature 6: Blackspot Visual Exploration & Risk Indicators",
         "Visualizes historical collision zones with color-coded severity tiers, incident tallies, and ripple animations.",
         "React Leaflet, CSS Keyframe Animations, Lucide React.",
         "`MapPage.jsx` maps blackspot objects to `Marker` components using custom `L.divIcon()` with pulsing rings.",
         "`MlProxyController:blackspots()` delegates to Flask `/blackspots`, reading `nagpur_accident_dataset.csv`.",
         "Optional admin sync with `accident_records` table.",
         "`MapPage.jsx`, `ml_service.py`, `blackspots.js`.",
         "Displays 20 Nagpur blackspot markers with detailed click popups.",
         "Error: Empty map display if CSV fails to parse on Flask server."),

        ("Feature 7: Individual Location Risk Prediction",
         "Predicts categorical risk (High, Medium, Low) for an arbitrary coordinate under specific environmental conditions.",
         "Random Forest Classifier, Scikit-learn, Spring Boot PredictionController, Flask `/predict-risk`.",
         "`PredictionController` in Spring Boot exposes `/api/predict-risk` for external automated testing and UI integration.",
         "Spring Boot verifies JWT and dispatches payload to Flask's `predict()` handler.",
         "None.",
         "`PredictionController.java`, `ml_service.py`, `ml_model.py`.",
         "Input: `{\"latitude\": 21.14, \"longitude\": 79.08, \"time_of_day\": 18}` -> Output: `{\"riskLevel\": \"HIGH\", \"confidence\": 0.85}`.",
         "Error: Returns HTTP 503 if model binary `model.pkl` failed to deserialize at startup."),

        ("Feature 8: Crowdsourced Road Hazard Reporting",
         "Allows authenticated drivers to submit localized roadway perils (potholes, waterlogging, accidents) with GPS coordinates.",
         "React Modal, Spring Boot HazardController, Spring Data JPA, PostgreSQL, STOMP WebSockets.",
         "User clicks map or 'Report Hazard' button in `MainLayout.jsx`. `ReportHazardModal.jsx` submits form.",
         "`HazardController:reportHazard()` binds user entity from JWT and delegates to `HazardService:reportAndBroadcast()`.",
         "`INSERT INTO reported_hazards (latitude, longitude, hazard_type, severity, reported_by_user_id, status) ...`",
         "`ReportHazardModal.jsx`, `HazardController.java`, `HazardService.java`, `ReportedHazard.java`.",
         "Input: Coordinates + type 'POTHOLE' -> Output: Saved `HazardDto` with broadcast to `/topic/hazards`.",
         "Error: HTTP 403 Forbidden if user is unauthenticated; HTTP 400 if coordinates are null."),

        ("Feature 9: Real-Time Hazard Proximity Warnings",
         "Alerts navigating drivers when an active community-reported hazard is located within 500 meters of their GPS position.",
         "React Custom Hook (`useProximityAlerts.js`), Haversine Formula, HTML5 Geolocation API.",
         "`useProximityAlerts` receives user GPS coordinates and filters active hazards where `distanceMeters <= 500`.",
         "Polls or caches active hazards from `GET /api/hazards`.",
         "`SELECT * FROM reported_hazards WHERE status = 'ACTIVE'`.",
         "`useProximityAlerts.js`, `ProximityAlertBanner.jsx`, `NavigatePage.jsx`.",
         "Outputs banner: 'Warning: POTHOLE reported 240 meters ahead!'.",
         "Error: Inaccurate warnings if browser GPS accuracy radius is poor (>100m)."),

        ("Feature 10: Turn-by-Turn Route Blackspot Lookahead",
         "Projects driver coordinates onto the route polyline and detects upcoming historical blackspots 0 to 500 meters ahead.",
         "React Custom Hook (`useRouteBlackspotAlert.js`), Vector Dot Product, Equirectangular Projection.",
         "Snaps driver position and blackspots to polyline segments; computes `distanceAheadMeters` along route.",
         "Client-side vector geometry calculation in JavaScript.",
         "None.",
         "`useRouteBlackspotAlert.js`, `NavigatePage.jsx`.",
         "Displays dismissible high-priority audio/visual alert banner with exact countdown distance.",
         "Error: Alert does not trigger if driver deviates more than 75 meters off the planned route."),

        ("Feature 11: Accident Risk Data Analytics & CSV Export",
         "Presents statistical distributions of Nagpur accidents with charts and raw dataset export.",
         "Recharts (BarChart, PieChart), React State, Client-side Blob CSV generator.",
         "`RiskAnalysisPage.jsx` fetches blackspots, computes severity and density breakdowns, and renders interactive graphs.",
         "`MlProxyController:blackspots()` streams data from Flask.",
         "Reads from `nagpur_accident_dataset.csv`.",
         "`RiskAnalysisPage.jsx`, `blackspots.js`.",
         "Visual charts + 1-click download of `nagpur_accident_dataset.csv`.",
         "Error: Charts render empty if dataset endpoint is blocked by browser CORS."),

        ("Feature 12: Administrative Governance Console",
         "Empowers system administrators to manage user accounts, moderate reported hazards, and curate blackspots.",
         "Spring Boot AdminController, Method Security (`ROLE_ADMIN`), React AdminPage.",
         "`AdminPage.jsx` verifies `user.role === 'admin'`. Displays tabs for Stats, Users, Hazards, and Blackspots.",
         "`AdminController` methods enforce `@PreAuthorize(\"hasAuthority('ROLE_ADMIN')\")` on all CRUD endpoints.",
         "Executes `UPDATE users SET active = false`, `UPDATE reported_hazards SET status = 'RESOLVED'`, etc.",
         "`AdminPage.jsx`, `AdminController.java`, `AdminStatsDto.java`.",
         "Full operational visibility: user toggling, hazard resolution, blackspot coordinate editing.",
         "Error: HTTP 403 Forbidden if non-admin user attempts to call `/api/admin/**` endpoints."),

        ("Feature 13: Emergency Auto-Alerts & Telemetry Fallbacks",
         "Protects routing stability when external environmental sensors or APIs fail to respond.",
         "OpenWeatherMap client, TomTom Flow client, Spring Boot RestTemplate, Defensive Mock Fallbacks.",
         "Triggered automatically during route generation or weather widget inspection.",
         "`WeatherService.java` and `TrafficService.java` check if API keys exist; if absent, return deterministic mock JSON.",
         "None.",
         "`WeatherService.java`, `TrafficService.java`, `ProxyController.java`.",
         "Output: Standardized telemetry with flag `mock: true`.",
         "Error: Prevents application crashing in non-commercial test environments.")
    ]

    for feat in features:
        flowables.append(h1(feat[0]))
        flowables.append(p(f"<b>1. Purpose:</b> {feat[1]}"))
        flowables.append(p(f"<b>2. Technologies:</b> {feat[2]}"))
        flowables.append(p(f"<b>3. Frontend Flow:</b> {feat[3]}"))
        flowables.append(p(f"<b>4. Backend Logic:</b> {feat[4]}"))
        flowables.append(p(f"<b>5. Database Mutations:</b> {feat[5]}"))
        flowables.append(p(f"<b>6. Relevant Source Files:</b> <code>{feat[6]}</code>"))
        flowables.append(p(f"<b>7. Sample Input & Output:</b> {feat[7]}"))
        flowables.append(p(f"<b>8. Troubleshooting & Common Errors:</b> {feat[8]}"))
        flowables.append(Spacer(1, 4))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 16 conducted an exhaustive review of all 13 production features in SafeRoute AI. We documented the complete data journey across "
        "frontend components, backend controllers, database tables, and mathematical ML models for each distinct user capability.",
        [
            ["Lookahead Detection", "Algorithmic projection that evaluates hazards located strictly ahead of the vehicle along a planned path."],
            ["Vector Dot Product", "Mathematical operation used in `useRouteBlackspotAlert` to project coordinates perpendicularly onto polyline segments."],
            ["Equirectangular Projection", "A localized flat-surface projection that approximates short geographical segments without complex ellipsoids."],
            ["Role-Based Guard", "Access control mechanism restricting sensitive administrative views to authenticated users with `ROLE_ADMIN`."],
            ["Fallback Routing", "Automatic degradation to secondary pathfinding services to guarantee 100% navigation uptime."]
        ],
        [
            "SafeRoute AI implements 13 complete features spanning authentication, navigation, telemetry, and administrative moderation.",
            "Route Lookahead detects blackspots 0 to 500 meters ahead strictly if the driver stays within 75 meters of the planned route.",
            "OSRM emergency fallback guarantees pathfinding continuity even during complete Python ML microservice outages.",
            "All administrative endpoints are guarded server-side by Spring Security's `@PreAuthorize` annotation."
        ],
        [
            "How does `useRouteBlackspotAlert.js` determine if a blackspot is ahead of the driver rather than behind them?",
            "What mathematical formula computes the perpendicular distance of a driver's GPS coordinate from a route polyline segment?",
            "Why must administrative authorization be enforced on the Spring Boot server rather than relying on React UI hiding?",
            "What happens if an authenticated user attempts to upvote their own reported hazard multiple times?",
            "How does `NavigatePage.jsx` handle coordinate snapping if a user clicks an origin point located in a body of water?"
        ],
        [
            "Which source file contains the vector projection logic for `projectOntoRoute()`?",
            "What exact threshold in meters is configured for `routeProximityMeters` in `useRouteBlackspotAlert.js`?",
            "Where in `AdminController.java` is the administrative user activation/deactivation endpoint implemented?",
            "What HTTP method is required to resolve a hazard via `/api/hazards/{id}/resolve`?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 17: COMPLETE REST API REFERENCE
    # =========================================================================
    flowables.extend(chapter_banner(17, "Complete REST API Reference & Payload Specifications"))

    flowables.append(p(
        "This chapter serves as the definitive reference manual for all RESTful endpoints in SafeRoute AI. Every route, required header, "
        "request schema, response schema, and status code is formally documented based strictly on verified source code controllers."
    ))

    flowables.append(h1("1. Spring Boot Backend APIs (Port 8080 / `/api`)"))

    spring_apis = [
        ("POST", "/api/auth/register", "Public", "Registers a new user account with BCrypt password hashing",
         "{\"name\": \"John Doe\", \"email\": \"john@example.com\", \"password\": \"secret123\"}",
         "{\"token\": \"eyJh...\", \"name\": \"John Doe\", \"email\": \"john@example.com\", \"role\": \"ROLE_USER\"}",
         "200 OK, 400 Bad Request (duplicate email/invalid input)"),

        ("POST", "/api/auth/login", "Public", "Authenticates user credentials and issues a stateless 24-hr Bearer JWT",
         "{\"email\": \"john@example.com\", \"password\": \"secret123\"}",
         "{\"token\": \"eyJh...\", \"name\": \"John Doe\", \"email\": \"john@example.com\", \"role\": \"ROLE_USER\"}",
         "200 OK, 401 Unauthorized (invalid credentials)"),

        ("POST", "/api/auth/init-admin", "Secret Guarded", "Bootstraps the primary administrator account using server secret",
         "{\"name\": \"Admin\", \"email\": \"admin@saferoute.com\", \"password\": \"adminPass\", \"secret\": \"ADMIN_INIT_SECRET\"}",
         "{\"token\": \"eyJh...\", \"name\": \"Admin\", \"role\": \"ROLE_ADMIN\"}",
         "200 OK, 403 Forbidden (invalid secret)"),

        ("GET", "/api/hazards", "Public", "Retrieves all currently active crowdsourced roadway hazards",
         "None",
         "[{\"id\": 1, \"latitude\": 21.12, \"longitude\": 79.09, \"hazardType\": \"POTHOLE\", \"severity\": \"MEDIUM\", \"status\": \"ACTIVE\"}]",
         "200 OK"),

        ("POST", "/api/hazards", "JWT Required", "Submits a new hazard report and broadcasts event to `/topic/hazards`",
         "{\"latitude\": 21.12, \"longitude\": 79.09, \"hazardType\": \"POTHOLE\", \"severity\": \"HIGH\", \"description\": \"Deep pit\"}",
         "{\"id\": 5, \"latitude\": 21.12, \"longitude\": 79.09, \"hazardType\": \"POTHOLE\", \"upvotes\": 0, \"status\": \"ACTIVE\"}",
         "200 OK, 401 Unauthorized, 400 Bad Request"),

        ("PUT", "/api/hazards/{id}/upvote", "JWT Required", "Increments the verification upvote counter for a reported hazard",
         "None",
         "{\"id\": 5, \"upvotes\": 1, \"status\": \"ACTIVE\"}",
         "200 OK, 404 Not Found"),

        ("PUT", "/api/hazards/{id}/resolve", "ROLE_ADMIN", "Marks a reported hazard as resolved, removing it from active map feeds",
         "None",
         "{\"id\": 5, \"status\": \"RESOLVED\"}",
         "200 OK, 403 Forbidden, 404 Not Found"),

        ("POST", "/api/safe-route", "JWT Required", "Proxies route coordinates to Python ML service with 90s timeout",
         "{\"origin\": {\"lat\": 21.12, \"lng\": 79.09}, \"destination\": {\"lat\": 21.15, \"lng\": 79.08}}",
         "{\"safeRoute\": [...], \"fastRoute\": [...], \"comparison\": {\"risk_reduction_pct\": 38.2}}",
         "200 OK, 504 Gateway Timeout, 500 Internal Error"),

        ("POST", "/api/predict-risk", "JWT Required", "Proxies multi-factor risk inference inquiry to Python Flask",
         "{\"latitude\": 21.12, \"longitude\": 79.09, \"time_of_day\": 18, \"weather\": \"Rain\"}",
         "{\"riskLevel\": \"HIGH\", \"confidence\": 0.88}",
         "200 OK, 503 Service Unavailable"),

        ("GET", "/api/weather?lat=&lon=", "Public", "Proxies OpenWeatherMap API with defensive mock fallback",
         "None (Query parameters: lat, lon)",
         "{\"weather\": \"CLEAR\", \"temperature\": 25.0, \"humidity\": 60, \"mock\": true}",
         "200 OK"),

        ("GET", "/api/traffic?lat=&lon=", "Public", "Proxies TomTom Flow API with defensive mock fallback",
         "None (Query parameters: lat, lon)",
         "{\"currentSpeed\": 40, \"freeFlowSpeed\": 60, \"trafficDensity\": \"MEDIUM\", \"mock\": true}",
         "200 OK"),

        ("GET", "/api/admin/stats", "ROLE_ADMIN", "Retrieves system-wide KPI metrics and hazard distribution tallies",
         "None",
         "{\"totalUsers\": 42, \"totalHazards\": 15, \"activeHazards\": 8, \"blackspotCount\": 20}",
         "200 OK, 403 Forbidden")
    ]

    for api in spring_apis:
        flowables.append(h2(f"{api[0]} {api[1]} ({api[2]})"))
        flowables.append(p(f"<b>Purpose:</b> {api[3]}"))
        flowables.append(p(f"<b>Request Body:</b> <code>{api[4]}</code>"))
        flowables.append(p(f"<b>Response Body:</b> <code>{api[5]}</code>"))
        flowables.append(p(f"<b>Status Codes:</b> {api[6]}"))
        flowables.append(Spacer(1, 4))

    flowables.append(h1("2. Python Flask Microservice APIs (Port 5001)"))
    flask_apis = [
        ("GET", "/health", "Public", "Deep health check verifying ML model state, tile count, and routing readiness",
         "None",
         "{\"status\": \"ok\", \"model_loaded\": true, \"routing_ready\": true, \"tile_info\": {\"tiles_available\": true, \"valid_tiles\": 16}}",
         "200 OK, 503 Degraded"),

        ("POST", "/predict-risk", "Public", "Direct Random Forest inference returning class prediction and confidence",
         "{\"latitude\": 21.12, \"longitude\": 79.09, \"time_of_day\": 18, \"weather\": \"Rain\", \"road_type\": \"Junction\"}",
         "{\"success\": true, \"riskLevel\": \"HIGH\", \"confidence\": 0.85, \"message\": \"High accident risk predicted...\"}",
         "200 OK, 503 Unavailable"),

        ("POST", "/safe-route", "Public", "Dual A* pathfinding over lazy GraphML tiles with 500-pt safety penalty",
         "{\"origin\": [21.12, 79.09], \"destination\": [21.15, 79.08]}",
         "{\"success\": true, \"safe_route\": {\"coords\": [...], \"distance_km\": 4.2, \"avg_risk\": 0.22}, \"fast_route\": {\"coords\": [...], \"distance_km\": 3.9, \"avg_risk\": 0.65}}",
         "200 OK, 400 Bad Coordinates, 500 Graph Error"),

        ("GET", "/geocode?q=&limit=", "Public", "Geocoding proxy querying Komoot Photon for address autocomplete",
         "None (Query: q=text, limit=int)",
         "[{\"name\": \"Dharampeth\", \"lat\": 21.12905, \"lon\": 79.06849, \"state\": \"Maharashtra\"}]",
         "200 OK"),

        ("GET", "/blackspots?risk=", "Public", "Streams canonical blackspots with optional risk tier filtering",
         "None (Optional Query: risk=HIGH)",
         "[{\"id\": 1, \"location\": \"Hingna T Point\", \"lat\": 21.09967, \"lng\": 78.98012, \"risk_level\": \"High\"}]",
         "200 OK"),

        ("GET", "/tiles/status", "Public", "Inspects tile cache memory consumption and valid GraphML file status",
         "None",
         "{\"tiles_available\": true, \"valid_tiles\": 16, \"routing_ready\": true, \"memory_cached_tiles\": 1}",
         "200 OK")
    ]

    for api in flask_apis:
        flowables.append(h2(f"{api[0]} {api[1]} ({api[2]})"))
        flowables.append(p(f"<b>Purpose:</b> {api[3]}"))
        flowables.append(p(f"<b>Request Body:</b> <code>{api[4]}</code>"))
        flowables.append(p(f"<b>Response Body:</b> <code>{api[5]}</code>"))
        flowables.append(p(f"<b>Status Codes:</b> {api[6]}"))
        flowables.append(Spacer(1, 4))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 17 compiled the comprehensive API reference specification. We documented all Spring Boot enterprise routes and Flask ML routes, "
        "specifying HTTP verbs, authentication constraints, request payloads, response structures, and HTTP status codes.",
        [
            ["Idempotence", "An API property where making multiple identical requests has the exact same side-effect as a single request (e.g., GET, PUT, DELETE)."],
            ["Bearer Token", "A security token granting access to anyone who bears it, passed in the HTTP `Authorization` header."],
            ["HTTP 504 Gateway Timeout", "A status code returned by a proxy gateway when an upstream server fails to respond within a timeout limit."],
            ["JSON Schema", "A declarative contract specifying the required types and structure of JSON request and response payloads."],
            ["Query String", "The part of a URL carrying non-hierarchical key-value pairs (e.g., `?q=Sitabuldi&limit=5`)."]
        ],
        [
            "Spring Boot hosts authenticated business endpoints at `/api/**` requiring Bearer JWT authorization.",
            "Administrative endpoints `/api/admin/**` are strictly guarded by `ROLE_ADMIN` checks.",
            "Python Flask operates at port 5001 and provides unauthenticated computational routes proxied by Spring Boot.",
            "Defensive mock APIs ensure `/api/weather` and `/api/traffic` always return 200 OK even without API keys."
        ],
        [
            "What HTTP status code is returned if an unauthenticated user attempts to report a hazard via `POST /api/hazards`?",
            "How does `init-admin` prevent unauthorized users from creating administrative accounts?",
            "What is the difference between `/api/safe-route` in Spring Boot and `/safe-route` in Python Flask?",
            "Why does the `/health` endpoint in Flask check both `model_loaded` and `tiles_available` before returning `ok`?",
            "What payload is returned by `/api/traffic` when no TomTom API key is configured in `application.properties`?"
        ],
        [
            "Which controller handles the `/api/ml/geocode` route in Spring Boot?",
            "What is the timeout duration in milliseconds applied to `/predict-risk` calls in `saferoute-ui/src/services/api.js`?",
            "Which HTTP method is utilized by `adminActivateUser()` in `api.js`?",
            "What JSON key indicates whether a route response was generated by the OSRM fallback engine?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 18: SOFTWARE TESTING & VERIFICATION
    # =========================================================================
    flowables.extend(chapter_banner(18, "Software Testing, Verification & Test Suite Coverage"))

    flowables.append(p(
        "Software testing in SafeRoute AI ensures that spatial algorithms converge accurately, security boundaries are enforced, "
        "and microservices communicate reliably without regression errors. The testing strategy integrates unit, integration, and mocking "
        "paradigms across all three programming environments."
    ))

    flowables.append(h1("1. Java Backend Testing (JUnit 5 & MockMvc)"))
    flowables.append(p(
        "The Spring Boot test suite (`src/test/java/`) employs <b>JUnit 5</b>, <b>MockMvc</b>, and <b>MockRestServiceServer</b> to validate "
        "backend resilience:"
    ))
    flowables.append(h2("A. MlServiceProxyTests.java"))
    flowables.append(p(
        "Validates that `MlService.java` accurately translates Flask microservice responses. Using `MockRestServiceServer`, it simulates Flask's "
        "`/health` endpoint under various failure modes, verifying that `routingReady` is reported as true <i>only when both the model is loaded "
        "and all 16 tiles are verified valid</i>."
    ))
    flowables.append(h2("B. SecurityAuthorizationIntegrationTests.java"))
    flowables.append(p(
        "Executes full integration tests against an in-memory <b>H2 Database</b> configured in PostgreSQL compatibility mode: "
        "`jdbc:h2:mem:saferoute-test;DB_CLOSE_DELAY=-1;MODE=PostgreSQL`. It verifies that unauthenticated requests to `/api/admin/**` return "
        "HTTP 403 Forbidden, that CORS `OPTIONS` preflight requests succeed without authentication, and that BCrypt hashes match registered passwords."
    ))

    flowables.append(h1("2. Python Test Suite: 25 Verified Pytest Tests"))
    flowables.append(p(
        "The Python ML microservice contains an exhaustive suite of <b>25 automated tests</b> executed via `pytest`. "
        "All 25 tests pass deterministically in the local repository:"
    ))

    py_test_headers = ["Test Suite File", "Test Count", "Key Verification Areas & Assertions"]
    py_test_data = [
        ["test_build_tiles_from_graphml.py", "2 Tests", "Validates that source GraphML streams correctly and that all 16 generated tiles match manifest checksums."],
        ["test_ml_service.py", "8 Tests", "Tests /health readiness probe, /predict-risk feature vector alignment, /safe-route error handling, and geocode proxying."],
        ["test_risk_router.py", "8 Tests", "Tests KD-Tree blackspot indexing, distance decay calculations, edge risk scoring, and A* route comparison metrics."],
        ["test_tile_router.py", "7 Tests", "Validates 4x4 coordinate-to-tile snapping, LRU tile caching, boundary overlap continuity, and corridor graph bounding."]
    ]
    flowables.append(create_table(py_test_headers, py_test_data, [160, 65, 285]))
    flowables.append(callout(
        "VERIFIED PYTEST TEST EXECUTION LOG",
        "Command: `python -m pytest MlService`\n"
        "Results: collected 25 items | 25 passed in 23.36s (100% pass rate across all suites).",
        kind='impl'
    ))

    flowables.append(h1("3. Frontend Testing: Node.js Test Runner"))
    flowables.append(p(
        "In `saferoute-ui/src/services/blackspots.test.js`, the frontend utilizes Node.js's native test runner (`node:test` and `node:assert/strict`) "
        "to verify that incoming blackspot JSON responses from Flask are parsed defensively, ensuring malformed or null payloads throw descriptive "
        "runtime exceptions rather than quietly corrupting map state."
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 18 examined the testing and verification architecture of SafeRoute AI. We documented the JUnit 5 integration tests simulating PostgreSQL "
        "in H2 memory, the MockRestServiceServer gateway tests, the 25 passing Pytest suites in Python, and Node.js frontend tests.",
        [
            ["JUnit 5", "The standard testing framework for Java applications, supporting modular assertions and parameterized test runners."],
            ["MockMvc", "Spring testing tool that allows testing MVC controllers by simulating HTTP requests without starting a full HTTP server."],
            ["MockRestServiceServer", "A mock server that intercepts client-side REST calls (RestTemplate) and returns mocked HTTP responses."],
            ["Pytest", "A mature, full-featured Python testing framework supporting fixtures, parameterized testing, and clean assertions."],
            ["In-Memory Database (H2)", "A lightweight, embedded relational database used during test execution to prevent mutating production data."]
        ],
        [
            "The project contains 25 automated Python pytest suites covering tile splitting, routing, and inference—all 100% passing.",
            "Spring Boot tests run against an in-memory H2 database configured in PostgreSQL dialect mode.",
            "`MlServiceProxyTests` verifies that ML health checks fail safely if tile files are missing or corrupted.",
            "Frontend unit tests verify that incoming blackspot JSON data is parsed and validated defensively."
        ],
        [
            "Why is an in-memory H2 database preferred over connecting to the live Supabase database during unit testing?",
            "How does `MockRestServiceServer` verify that `MlService.java` sets the correct HTTP headers and URLs?",
            "What specific test in `test_tile_router.py` verifies that road segments do not break across tile borders?",
            "Why should machine learning model evaluation tests avoid using synthetic duplicated records?",
            "How does `test_ml_service.py` test Flask endpoints without starting a standalone Gunicorn process?"
        ],
        [
            "What command is executed in the terminal to run the complete Python test suite?",
            "Which Spring Boot test class verifies that CORS preflight `OPTIONS` requests succeed without credentials?",
            "Which JavaScript test file verifies the parsing logic of `parseBlackspotsResponse()`?",
            "What exact number of tests are collected and passed by pytest in `MlService`?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 19: DEVOPS, DOCKER & CLOUD DEPLOYMENT
    # =========================================================================
    flowables.extend(chapter_banner(19, "DevOps, Multi-Stage Docker & Cloud Deployment"))

    flowables.append(p(
        "Modern cloud applications require deterministic, automated deployment architectures. SafeRoute AI is deployed across a distributed "
        "cloud topology utilizing <b>Docker Multi-Stage Builds</b>, <b>Vercel Static Hosting</b>, <b>Render Container Services</b>, and "
        "<b>Supabase PostgreSQL</b>."
    ))

    flowables.append(h1("1. Production Deployment Topology"))
    flowables.append(code_box(
        "+-------------------------------------------------------------------------+\n"
        "|                       PRODUCTION CLOUD TOPOLOGY                         |\n"
        "+-------------------------------------------------------------------------+\n"
        "|                                                                         |\n"
        "|   [ Vercel CDN Host ]                                                   |\n"
        "|   https://safe-route-ai-tau.vercel.app                                  |\n"
        "|   - Static React 18 SPA (Vite Production Build)                         |\n"
        "|   - Injects VITE_API_BASE_URL pointing to Render Backend                |\n"
        "|                         |                                               |\n"
        "|                         | HTTPS / REST (Cross-Origin CORS)              |\n"
        "|                         v                                               |\n"
        "|   [ Render Web Service - Java Backend ]                                 |\n"
        "|   https://saferoute-backend-uzx3.onrender.com                           |\n"
        "|   - Multi-stage Docker Container (eclipse-temurin:17-jre)               |\n"
        "|   - Manages JWT Auth, CORS Whitelist, and Database Persistence          |\n"
        "|             |                                     |                     |\n"
        "|             | JDBC Wire Protocol (SSL)            | Internal HTTP REST  |\n"
        "|             v                                     v                     |\n"
        "|   [ Supabase Cloud ]                    [ Render Web Service - ML ]     |\n"
        "|   PostgreSQL 15+ (AWS ap-south-1)       https://saferoute-ml...         |\n"
        "|   - Connection pooler over Port 5432    - Docker (python:3.11-slim)     |\n"
        "|                                         - Pre-generated 16 Tiles        |\n"
        "|                                         - Gunicorn (1 worker, 2 threads)|\n"
        "+-------------------------------------------------------------------------+",
        language="text"
    ))

    flowables.append(h1("2. Multi-Stage Docker Architecture for Java Backend"))
    flowables.append(p(
        "To minimize cloud container attack surfaces and storage footprints, root `Dockerfile` deploys a <b>Two-Stage Multi-Stage Build</b>:"
    ))
    flowables.append(code_box(
        "# Stage 1: Maven Build Container (Temporary)\n"
        "FROM maven:3.9-eclipse-temurin-17 AS build\n"
        "WORKDIR /app\n"
        "COPY pom.xml .\n"
        "COPY src ./src\n"
        "RUN mvn clean package -DskipTests\n"
        "\n"
        "# Stage 2: Minimal Distroless JRE Runtime Container (Final Image)\n"
        "FROM eclipse-temurin:17-jre\n"
        "WORKDIR /app\n"
        "COPY --from=build /app/target/*.jar app.jar\n"
        "EXPOSE 8080\n"
        "ENTRYPOINT [\"sh\", \"-c\", \"java -Dserver.port=${PORT:-8080} -jar app.jar\"]",
        language="dockerfile"
    ))
    flowables.append(p(
        "<b>The DevOps Benefit:</b> The heavy Maven build tools, local repository caches, and source code files remain confined to Stage 1. "
        "The final production container contains exclusively the lightweight JRE binary and compiled JAR (`app.jar`), reducing image size by over 70% "
        "and eliminating compiler tools from production."
    ))

    flowables.append(h1("3. Python ML Service Dockerfile & Pre-Tile Generation"))
    flowables.append(p(
        "In `MlService/Dockerfile`, the container build process is uniquely architected to solve cloud memory constraints:"
    ))
    flowables.append(bullet("<b>1. Environment Constraints:</b> Sets `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, and `NUMEXPR_NUM_THREADS=1` to prevent underlying numerical linear algebra libraries from spawning uncontrolled thread pools."))
    flowables.append(bullet("<b>2. Build-Time Tile Synthesis:</b> Executes `RUN python -u build_tiles_from_graphml.py --overwrite`. This generates and validates all 16 GraphML tiles <i>during image build</i> on Render's build servers, rather than wasting runtime memory during container startup."))
    flowables.append(bullet("<b>3. Semantic Graph Validation:</b> Executes an assertion verifying that all 16 tiles exist, that total node and edge counts are non-zero, and that `_manifest_matches_source()` returns true before the image layer is committed."))

    flowables.append(h1("4. Environment Variables Management & Secret Hygiene"))
    flowables.append(callout(
        "SECURITY HYGIENE: SECRETS MUST NEVER BE COMMITTED",
        "SafeRoute AI strictly isolates credentials from Git tracking using environment variables. In `application.properties`, secrets are injected "
        "via Spring property placeholders: `DB_PASSWORD=${DB_PASSWORD}`, `APP_JWT_SECRET=${APP_JWT_SECRET}`, and `ADMIN_INIT_SECRET=${ADMIN_INIT_SECRET}`. "
        "Never commit plaintext passwords or production JWT secrets to source repositories.",
        kind='warn'
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 19 detailed the DevOps and cloud deployment infrastructure. We diagrammed the multi-cloud topology spanning Vercel, Render, and Supabase, "
        "analyzed the two-stage Java Dockerfile, explained build-time tile generation in Python Docker, and emphasized secret management hygiene.",
        [
            ["Multi-Stage Build", "A Docker pattern using multiple `FROM` instructions to keep build dependencies out of the final runtime image."],
            ["PaaS (Platform as a Service)", "Cloud hosting platforms (Render, Vercel) that abstract server hardware and automate container deployments."],
            ["Container Layering", "Docker image architecture where each command creates a cached, read-only filesystem layer."],
            ["Thread Pinning", "Configuring linear algebra libraries (`OMP_NUM_THREADS=1`) to prevent excessive memory and CPU thread consumption."],
            ["Secret Hygiene", "Practices ensuring passwords, API keys, and cryptographic secrets are never stored in source code repositories."]
        ],
        [
            "The React frontend is hosted on Vercel; Java backend and Python ML are hosted on Render; PostgreSQL is hosted on Supabase.",
            "Multi-stage Docker builds reduce the Spring Boot container footprint by discarding Maven compilers.",
            "GraphML tiles are pre-generated during Docker image build to prevent runtime OOM crashes on Render.",
            "Numerical thread pools are pinned to 1 to enforce strict RAM boundaries."
        ],
        [
            "Why is a multi-stage Docker build superior to a single-stage build for a Java Spring Boot microservice?",
            "What error occurs if Render attempts to mount an external persistent disk over `/app/data/tiles` in the ML container?",
            "How does `VITE_API_BASE_URL` configure the React frontend to communicate with Render in production?",
            "Why must `CORS_ALLOWED_ORIGINS` be explicitly configured when frontend and backend reside on different domains?",
            "What security risk arises if an attacker obtains the `APP_JWT_SECRET` environment variable?"
        ],
        [
            "What base Docker image is used for the runtime stage of the Spring Boot backend?",
            "What base Docker image is used for the Python ML microservice container?",
            "Which script is executed during Docker build in `MlService/Dockerfile` to generate tiles?",
            "What port placeholder `${PORT:-8080}` is bound in the Spring Boot Dockerfile ENTRYPOINT?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 20: TROUBLESHOOTING GUIDE & HISTORICAL CHALLENGES
    # =========================================================================
    flowables.extend(chapter_banner(20, "Troubleshooting Guide & Verified Historical Challenges"))

    flowables.append(p(
        "Developing and deploying an advanced multi-tier geospatial system inevitably uncovers subtle, real-world engineering hurdles. "
        "This chapter documents <b>11 confirmed historical technical challenges</b> encountered across SafeRoute AI's development lifecycle, "
        "explaining their exact symptoms, root causes, and verified production resolutions."
    ))

    issues = [
        ("Issue 1: Render ML Service SIGKILL (OOM-Killed) on Startup",
         "The Python ML microservice on Render repeatedly crashed during container startup with `SIGKILL / Exit Code 137`.",
         "Loading the complete unpartitioned Nagpur GraphML network (~45,000 nodes/edges) into NetworkX exceeded the strict 512MB RAM ceiling of Render Free Tier.",
         "Engineered the 16-tile lazy spatial graph partition (`tile_router.py`). Sliced the network into a 4x4 grid during Docker image build, loading tiles only on demand with LRU cache bounds (`MAX_TILES=1`)."),

        ("Issue 2: 504 Gateway Timeout During Route Pathfinding",
         "Frontend requests to `/api/safe-route` timed out after 15 seconds, returning an HTTP 504 error.",
         "Spring Boot's default `RestTemplate` read timeout was configured to 15 seconds. On cold-start Render instances, initializing Python tiles and executing A* required up to 35 seconds.",
         "Created a dedicated `@Bean(\"mlRestTemplate\")` in `AppConfig.java` configuring `setConnectTimeout(10000)` (10s) and `setReadTimeout(90000)` (90s)."),

        ("Issue 3: Stale or Empty Tile Files in Docker Build Context",
         "Routing failed in production because tile files tracked in Git were header-only stubs containing zero edges.",
         "Render's native Python runtime served tracked empty files without running tile generation scripts.",
         "Migrated ML service to a Dockerized Render deployment. Added `RUN python -u build_tiles_from_graphml.py --overwrite` and semantic assertions during Docker build."),

        ("Issue 4: Browser CORS Preflight 403 on Deployed Frontend",
         "React frontend deployed on Vercel could not make requests to Render Spring Boot backend; browser console logged `CORS Missing Allow Origin`.",
         "Spring Security intercepted HTTP `OPTIONS` preflight requests and rejected them as unauthenticated before CORS headers could be applied.",
         "Added `.requestMatchers(HttpMethod.OPTIONS, \"/**\").permitAll()` at the top of `SecurityConfig.java` and configured explicit allowed origins in `AppConfig.corsConfigurationSource()`."),

        ("Issue 5: Relative API URL Failure in Vercel Production SPA",
         "Production frontend requests were dispatched to `https://safe-route-ai-tau.vercel.app/api/...` resulting in 404 HTML responses instead of reaching the backend.",
         "In development, Vite proxies relative `/api` paths to `localhost:8080`. In production, relative paths resolve against the static Vercel host.",
         "Updated `saferoute-ui/src/services/api.js` to strictly require `VITE_API_BASE_URL` in production, appending `/api` prefix exactly once and throwing an explicit configuration error if missing."),

        ("Issue 6: Duplicate Blackspot IDs Causing Model Inconsistencies",
         "`ml_model.py` training script previously crashed or produced distorted predictions when dataset records shared duplicate IDs.",
         "Raw CSV contained conflicting attribute data under identical blackspot identity numbers.",
         "Implemented `load_clean_blackspots()` in `ml_model.py`, adding explicit assertions that reject conflicting duplicate IDs and backing up prior data before writing cleaned outputs."),

        ("Issue 7: Supabase Connection Pool Exhaustion",
         "Spring Boot backend threw `PSQLException: FATAL: remaining connection slots are reserved for non-replication superuser connections`.",
         "Direct connections to PostgreSQL port 5432 exhausted Supabase's max connection limits during burst concurrent operations.",
         "Switched `spring.datasource.url` to Supabase's Transaction Connection Pooler (`aws-0-ap-south-1.pooler.supabase.com:5432/postgres?sslmode=require`)."),

        ("Issue 8: Broken Leaflet Marker Icons in Production Bundles",
         "After building the React SPA with `npm run build`, map marker icons failed to appear, rendering as broken image rectangles.",
         "Vite bundles images into hashed assets (`assets/marker-xxx.png`). Leaflet's internal CSS hardcodes relative image lookups that bypass Vite's asset manifest.",
         "Overrode Leaflet's default icon loader in `MapPage.jsx` and `NavigatePage.jsx` by deleting `L.Icon.Default.prototype._getIconUrl` and setting absolute CDN URLs via Unpkg."),

        ("Issue 9: False Blackspot Proximity Warnings from GPS Drift",
         "Drivers received proximity alert banners while parked at home or driving on safe parallel avenues.",
         "Raw browser GPS reported large accuracy circles (>150 meters), and simple radial distance did not check if the blackspot lay along the actual planned route.",
         "Enhanced `useRouteBlackspotAlert.js` with GPS accuracy filtering (`maxGpsAccuracyMeters = 100`) and polyline projection requiring the blackspot to lie strictly ahead along the route corridor within 75m."),

        ("Issue 10: Inadmissible Heuristic Causing Suboptimal A* Paths",
         "Initial routing experiments produced paths that took irrational detours or failed to converge.",
         "An early experimental heuristic included estimated risk penalties in $h(n)$, causing $h(n) > h^*(n)$ (overestimating cost), which violated A* admissibility.",
         "Restricted the A* heuristic $h(n)$ strictly to physical straight-line Haversine distance, embedding risk penalties exclusively in edge traversal weights $g(n)$."),

        ("Issue 11: JWT Expiration Desynchronization in UI Session",
         "Users were abruptly booted from navigation mid-journey with cryptic 'Token Expired' errors.",
         "Frontend cached JWT in `localStorage` without evaluating client-side expiration timestamps, failing to warn the driver before token invalidation.",
         "Added defensive token decoding in `AuthContext.jsx` that inspects expiration claims, prompting users gracefully and clearing stale sessions.")
    ]

    for iss in issues:
        flowables.append(h1(iss[0]))
        flowables.append(p(f"<b>Symptoms:</b> {iss[1]}"))
        flowables.append(p(f"<b>Root Cause:</b> {iss[2]}"))
        flowables.append(p(f"<b>Verified Resolution:</b> {iss[3]}"))
        flowables.append(Spacer(1, 4))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 20 compiled a real-world troubleshooting guide detailing 11 verified technical challenges. We analyzed Out-of-Memory crashes, "
        "504 gateway timeouts, CORS preflight rejections, Supabase connection pooling, Vite bundler asset fixes, and heuristic admissibility proofs.",
        [
            ["SIGKILL (Exit Code 137)", "An operating system signal indicating that a process was forcefully terminated due to exceeding physical RAM limits."],
            ["Connection Pool Exhaustion", "A database failure occurring when all concurrent database connections are occupied, rejecting new requests."],
            ["CORS Preflight", "An automated HTTP `OPTIONS` request sent by browsers before cross-origin calls to verify server permissions."],
            ["Asset Bundling", "The process where Vite compiles and hashes static assets (CSS, images) into optimized production bundles."],
            ["GPS Drift", "Inaccuracy in satellite geolocation caused by atmospheric interference, tall buildings, or multipath reflections."]
        ],
        [
            "Cloud OOM errors on Render were resolved by implementing 16-tile lazy spatial partitioning.",
            "Spring Boot ML gateway read timeouts were expanded from 15 seconds to 90 seconds to handle cold starts.",
            "Supabase connection exhaustion was solved by routing traffic through Supabase's AWS connection pooler.",
            "Leaflet marker 404 bugs were fixed by explicitly overriding icon URLs to use reliable Unpkg CDN mirrors."
        ],
        [
            "Why did loading the complete Nagpur GraphML network into NetworkX cause a SIGKILL error on Render?",
            "What happens if an HTTP `OPTIONS` preflight request is rejected with a 403 status code by Spring Security?",
            "How does `useRouteBlackspotAlert.js` prevent false alerts caused by inaccurate GPS readings?",
            "Why did embedding risk penalties in the A* heuristic function $h(n)$ break the algorithm's optimality guarantee?",
            "What is the difference between connecting to PostgreSQL port 5432 directly versus using a transaction connection pooler?"
        ],
        [
            "What timeout values (connect and read) are configured in `AppConfig.java` for `mlRestTemplate`?",
            "Which script was added to the Dockerfile to prevent stale tile files from being deployed?",
            "What method is called in `SecurityConfig.java` to permit CORS preflight requests without authentication?",
            "What threshold in meters is configured for `maxGpsAccuracyMeters` in `useRouteBlackspotAlert.js`?"
        ]
    ))
    flowables.append(PageBreak())

    return flowables
