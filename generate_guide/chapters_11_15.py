"""
SafeRoute AI Study Guide - Chapters 11 to 15
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, USABLE_WIDTH, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT,
    p, bullet, num_item, h1, h2, h3, chapter_banner, callout, code_box,
    formula_box, create_table, chapter_summary_section
)

def get_chapters_11_15():
    flowables = []

    # =========================================================================
    # CHAPTER 11: PYTHON FLASK ML MICROSERVICE & LAZY TILE ROUTING
    # =========================================================================
    flowables.extend(chapter_banner(11, "Python Flask ML Microservice & Lazy Tile Routing"))

    flowables.append(p(
        "The Python ML microservice (`MlService/ml_service.py`) serves as the computational powerhouse of SafeRoute AI. Operating on "
        "port 5001 (or as assigned by Render's `$PORT`), this service encapsulates statistical inference, OpenStreetMap graph traversal, "
        "and geospatial geocoding proxies behind a lightweight Flask REST interface."
    ))

    flowables.append(h1("1. Flask Architecture & Application Bootstrap"))
    flowables.append(p(
        "During startup, Flask initializes logging, parses optional `.env` configurations, configures cross-origin resource sharing via `flask_cors.CORS`, "
        "and triggers background loading of the trained Random Forest model (`load_model()`)."
    ))
    flowables.append(code_box(
        "# Gunicorn WSGI startup command from Dockerfile:\n"
        "exec gunicorn --bind 0.0.0.0:${PORT:-5001} --workers 1 --threads 2 --timeout 120 ml_service:app",
        language="bash"
    ))
    flowables.append(callout(
        "PRODUCTION THREADING CONFIGURATION",
        "Notice that Gunicorn is explicitly configured with `--workers 1 --threads 2`. Because NetworkX graph structures consume substantial "
        "RAM, spawning multiple worker processes would duplicate graph memory in separate process spaces, causing immediate Out-of-Memory (OOM) "
        "crashes on low-memory cloud hosts (like Render Free Tier 512MB RAM). A single worker with two POSIX threads ensures thread-safe, shared-memory routing.",
        kind='important'
    ))

    flowables.append(h1("2. Verified Flask REST API Endpoints"))
    flowables.append(p("The service exposes seven distinct HTTP endpoints:"))
    flask_ep_headers = ["Method", "Path", "Controller Function", "Primary Responsibility"]
    flask_ep_data = [
        ["GET", "/", "root()", "Returns system overview, available endpoints, and runtime operational status"],
        ["GET", "/health", "health()", "Comprehensive readiness probe: verifies model_loaded, routing_ready, and tile availability"],
        ["POST", "/predict-risk", "predict()", "Ingests feature parameters and executes Random Forest risk classification"],
        ["POST", "/safe-route", "safe_route()", "Snaps coordinates to road graph and computes dual A* path comparison"],
        ["GET", "/geocode", "geocode_proxy()", "Proxies textual place queries to the Komoot Photon geocoding engine"],
        ["GET", "/blackspots", "get_blackspots()", "Streams filtered accident blackspot coordinates from canonical CSV"],
        ["GET", "/tiles/status", "tiles_status()", "Inspects lazy tile cache health, valid tile counts, and memory footprint"]
    ]
    flowables.append(create_table(flask_ep_headers, flask_ep_data, [60, 95, 120, 235]))

    flowables.append(h1("3. The Lazy Tile Subsystem: Solving Cloud OOM Limits"))
    flowables.append(p(
        "One of the most sophisticated engineering achievements in SafeRoute AI is the <b>Lazy Tile Routing Subsystem</b> (`tile_router.py` and "
        "`build_tiles_from_graphml.py`)."
    ))
    flowables.append(h2("The Cloud Memory Problem"))
    flowables.append(p(
        "The complete metropolitan road network of Nagpur (`nagpur_road_network.graphml`) comprises tens of thousands of nodes and edges. "
        "Parsing this entire XML GraphML file into a NetworkX `MultiDiGraph` requires over 450 MB of memory. When combined with Python runtime overhead, "
        "NumPy buffers, and scikit-learn model allocations, memory utilization easily exceeded the strict 512 MB RAM ceiling of cloud hosting providers, "
        "triggering instantaneous `SIGKILL (OOM-Killed)` errors during server deployment."
    ))

    flowables.append(h2("The 16-Tile Overlapping Spatial Grid Solution"))
    flowables.append(p(
        "To resolve this, the Nagpur metropolitan bounding box ($21.06^\\circ\\text{N}$ to $21.23^\\circ\\text{N}$, $79.00^\\circ\\text{E}$ to $79.18^\\circ\\text{E}$) "
        "is partitioned into a <b>4x4 grid yielding exactly 16 discrete geographic tiles</b> (`tile_00_00.graphml` through `tile_03_03.graphml`)."
    ))
    flowables.append(bullet("<b>Pre-Generation at Image Build:</b> Rather than slicing graphs dynamically at runtime, `build_tiles_from_graphml.py` streams the source GraphML during the Docker build step, writing 16 valid sub-graph files into `MlService/data/tiles/` alongside a cryptographic `tile_manifest.json`."))
    flowables.append(bullet("<b>0.005° (~500m) Boundary Overlap:</b> Adjacent tiles share a 0.005-degree spatial margin. This overlap guarantees that road segments traversing tile boundaries maintain continuous topological connectivity, preventing artificial dead ends at partition borders."))
    flowables.append(bullet("<b>On-Demand Corridor Loading with LRU Eviction:</b> When a route request arrives, `tile_router.py` calculates which tiles span the direct origin-to-destination corridor (capped at `MAX_ROUTE_TILES = 8`). It loads only those specific tiles, synthesizes a bounded sub-graph, executes A*, and releases memory via an LRU cache (`MAX_TILES = 1`)."))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 11 detailed the Python Flask ML microservice. We analyzed its seven production REST endpoints, the Gunicorn single-worker multi-threaded "
        "deployment model, and the 16-tile lazy spatial graph architecture that conquered cloud Out-of-Memory constraints.",
        [
            ["WSGI Worker", "An independent OS process managed by Gunicorn to handle concurrent HTTP requests."],
            ["OOM-Killed", "An operating system action that terminates a process exceeding its allocated physical RAM limits."],
            ["Spatial Partitioning", "Dividing a continuous geographical dataset into discrete, manageable sub-regions."],
            ["Boundary Overlap (0.005°)", "A buffer margin added to tile borders to ensure road edges remain unbroken across partitions."],
            ["LRU Cache", "Least Recently Used caching policy that automatically discards old entries when capacity limits are reached."]
        ],
        [
            "The Flask ML microservice runs on port 5001 and serves risk predictions and A* routes via REST APIs.",
            "Gunicorn is configured with `--workers 1 --threads 2` to prevent memory duplication on Render.",
            "Nagpur's road network is pre-partitioned into a 4x4 grid of 16 overlapping GraphML tiles.",
            "Lazy tile routing enables fast pathfinding while keeping peak memory usage well under 250 MB."
        ],
        [
            "Why does spawning 4 Gunicorn workers cause Out-of-Memory crashes on a 512MB RAM cloud instance?",
            "What would happen to route calculation if adjacent GraphML tiles had zero boundary overlap?",
            "How does `build_tiles_from_graphml.py` stream large XML files without loading the entire document into memory?",
            "What does the `/health` endpoint verify before declaring that `routing_ready` is true?",
            "How does `tile_router.py` handle a situation where a tile file is corrupted or missing on disk?"
        ],
        [
            "What environment variable sets the tile storage directory in `tile_router.py`?",
            "What is the maximum number of corridor tiles (`MAX_ROUTE_TILES`) that can be loaded for a single route?",
            "Which script validates that all 16 tiles exist and match the source GraphML during Docker build?",
            "What HTTP status code does `/health` return when the ML service is ready?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 12: JAVA & SPRING BOOT BACKEND MICROSERVICE
    # =========================================================================
    flowables.extend(chapter_banner(12, "Java & Spring Boot Backend Microservice"))

    flowables.append(p(
        "The Java backend (`src/main/java/com/saferoute/project/`) represents the enterprise backbone of SafeRoute AI. Built with "
        "<b>Java 17 LTS</b> and <b>Spring Boot 3.4.6</b>, this service provides stateless security, relational persistence via Spring Data JPA, "
        "HTTP proxying to the Python microservice, and real-time STOMP WebSocket hazard broadcasting."
    ))

    flowables.append(h1("1. Architectural Tiering & Package Structure"))
    flowables.append(p(
        "The backend strictly implements the <b>Controller-Service-Repository-Entity</b> architectural pattern, enforcing rigorous separation of concerns:"
    ))
    flowables.append(bullet("`config/`: Infrastructure beans (`AppConfig`, `SecurityConfig`, `WebSocketConfig`, `GlobalExceptionHandler`)."))
    flowables.append(bullet("`controller/`: REST endpoints (`AuthController`, `HazardController`, `RoutingController`, `PredictionController`, `AdminController`, `MlProxyController`, `ProxyController`)."))
    flowables.append(bullet("`service/`: Business logic, proxy coordination, and external clients (`AuthService`, `HazardService`, `MlService`, `WeatherService`, `TrafficService`)."))
    flowables.append(bullet("`repository/`: Spring Data JPA interfaces (`UserRepository`, `HazardRepository`, `AccidentRecordRepository`)."))
    flowables.append(bullet("`model/`: Jakarta Persistence entities (`User`, `ReportedHazard`, `AccidentRecord`)."))
    flowables.append(bullet("`dto/`: Strongly typed Data Transfer Objects (`LoginRequest`, `RegisterResponse`, `RouteRequest`, `RouteResponse`, `HazardDto`, etc.)."))
    flowables.append(bullet("`security/`: JWT token mechanics (`JwtUtil`, `JwtAuthFilter`, `UserDetailsServiceImpl`)."))

    flowables.append(h1("2. Stateless Security Architecture: JJWT & BCrypt"))
    flowables.append(p(
        "SafeRoute AI completely eschews traditional server-side `HttpSession` state in favor of stateless <b>JSON Web Tokens (JWT)</b>:"
    ))
    flowables.append(h2("Authentication & Password Encryption"))
    flowables.append(p(
        "When a user registers via `AuthController:register()`, `AuthService` hashes the plaintext password using <b>BCrypt</b> (10 salt rounds) "
        "before persisting the `User` entity to PostgreSQL. Raw passwords never touch the database."
    ))
    flowables.append(h2("JWT Lifecycle & Per-Request Filter Pipeline"))
    flowables.append(p(
        "Upon successful authentication at `POST /api/auth/login`, `JwtUtil.generateToken()` issues a digitally signed Bearer token with a 24-hour "
        "expiration (`86400000 ms`). The token payload encodes the user's email subject, issued timestamp, expiration timestamp, and user role (`ROLE_USER` or `ROLE_ADMIN`).<br/>"
        "On every incoming HTTP request, Spring Security's filter chain intercepts the call via `JwtAuthFilter`:"
    ))
    flowables.append(code_box(
        "// From JwtAuthFilter.java:\n"
        "String authHeader = request.getHeader(\"Authorization\");\n"
        "if (authHeader != null && authHeader.startsWith(\"Bearer \")) {\n"
        "    String token = authHeader.substring(7);\n"
        "    String email = jwtUtil.extractUsername(token);\n"
        "    if (email != null && SecurityContextHolder.getContext().getAuthentication() == null) {\n"
        "        UserDetails userDetails = userDetailsService.loadUserByUsername(email);\n"
        "        if (jwtUtil.isTokenValid(token, userDetails)) {\n"
        "            UsernamePasswordAuthenticationToken authToken = \n"
        "                new UsernamePasswordAuthenticationToken(userDetails, null, userDetails.getAuthorities());\n"
        "            SecurityContextHolder.getContext().setAuthentication(authToken);\n"
        "        }\n"
        "    }\n"
        "}\n"
        "filterChain.doFilter(request, response);",
        language="java"
    ))

    flowables.append(h1("3. The Spring Boot to Python ML Service Bridge (`MlService.java`)"))
    flowables.append(p(
        "Rather than forcing client browsers to maintain multiple authenticated connections to different servers, Spring Boot acts as an "
        "intelligent application gateway. In `MlService.java`, Spring Boot uses a custom-configured `RestTemplate` bean to proxy requests to Flask:"
    ))
    flowables.append(code_box(
        "// From AppConfig.java:\n"
        "@Bean(\"mlRestTemplate\")\n"
        "public RestTemplate mlRestTemplate() {\n"
        "    SimpleClientHttpRequestFactory factory = new SimpleClientHttpRequestFactory();\n"
        "    factory.setConnectTimeout(10000); // 10s connect\n"
        "    factory.setReadTimeout(90000);    // 90s read for graph routing\n"
        "    return new RestTemplate(factory);\n"
        "}",
        language="java"
    ))

    flowables.append(h1("4. Real-Time Hazard Broadcasting via WebSockets"))
    flowables.append(p(
        "In `WebSocketConfig.java`, SafeRoute AI enables an in-memory STOMP message broker. When a driver reports a hazard via `HazardService:reportAndBroadcast()`, "
        "the service saves the entity to PostgreSQL and immediately dispatches a real-time event via `SimpMessagingTemplate.convertAndSend(\"/topic/hazards\", dto)`. "
        "All connected browser clients subscribed to `/topic/hazards` receive the update instantaneously."
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 12 explored the Java Spring Boot backend. We analyzed its layered architecture, stateless BCrypt and JWT security pipeline, "
        "the dedicated `mlRestTemplate` gateway bridge, and STOMP WebSocket real-time hazard broadcasting.",
        [
            ["Stateless Authentication", "Security paradigm where the server stores no session state, relying entirely on self-contained signed tokens."],
            ["BCrypt", "A slow, adaptive cryptographic hash function designed specifically to protect passwords against brute-force attacks."],
            ["SecurityContextHolder", "The core Spring Security class storing security context details (including currently authenticated principals)."],
            ["RestTemplate", "Spring's synchronous client for executing HTTP requests, consuming RESTful web services."],
            ["STOMP Broker", "Simple Text Oriented Messaging Protocol broker managing publish-subscribe destinations like `/topic/hazards`."]
        ],
        [
            "Spring Boot 3.4.6 acts as an enterprise gateway, securing endpoints and mediating database transactions.",
            "Passwords are protected using BCrypt hashing before persistence to PostgreSQL.",
            "JWT tokens carry user identities and role claims (`ROLE_USER`, `ROLE_ADMIN`) with 24-hour expiration.",
            "`mlRestTemplate` is tuned with a 90-second read timeout to accommodate cold starts and complex graph traversals."
        ],
        [
            "Why is stateless JWT authentication preferable to stateful `HttpSession` in modern distributed web systems?",
            "What is the role of `UserDetailsServiceImpl` during the execution of `JwtAuthFilter`?",
            "How does `SecurityConfig.java` enforce that only administrators can access `/api/admin/**` endpoints?",
            "What happens if the Python ML microservice takes 95 seconds to calculate a route?",
            "How does `SimpMessagingTemplate` broadcast hazard reports without blocking the primary HTTP request thread?"
        ],
        [
            "What expiration time in milliseconds is configured for JWT tokens in `application.properties`?",
            "Which annotation is placed on `SecurityConfig` to enable method-level security guards like `@PreAuthorize`?",
            "Where in `HazardController.java` is the `/api/hazards/{id}/resolve` endpoint declared?",
            "What is the default URL configured for the ML microservice in `application.properties`?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 13: REACT 18 FRONTEND ARCHITECTURE & UX
    # =========================================================================
    flowables.extend(chapter_banner(13, "React 18 Frontend Architecture & User Experience"))

    flowables.append(p(
        "The frontend of SafeRoute AI (`saferoute-ui/`) is a high-performance, single-page application (SPA) built on <b>React 18</b> "
        "and bundled with <b>Vite 5</b>. Engineered for real-time responsiveness and intuitive geospatial exploration, the interface "
        "harmoniously combines interactive Leaflet maps, dynamic route visualizers, and community hazard submission workflows."
    ))

    flowables.append(h1("1. Application Lifecycle & State-Driven Navigation"))
    flowables.append(p(
        "In `saferoute-ui/src/App.jsx`, the application departs from standard URL-based React Router routing in favor of an optimized, "
        "<b>State-Driven View Architecture</b>. This design prevents page reloads and preserves volatile map state (such as zoom level and active polylines):"
    ))
    flowables.append(code_box(
        "// From App.jsx:\n"
        "function AppInner() {\n"
        "  const { user, logout } = useAuth();\n"
        "  const [activePage, setActivePage] = useState('map');\n"
        "  \n"
        "  if (!user) return <LoginPage />;\n"
        "  \n"
        "  const isAdmin = user.role === 'admin';\n"
        "  const safeActivePage = (activePage === 'admin' && !isAdmin) ? 'map' : activePage;\n"
        "  \n"
        "  const pageMap = {\n"
        "    map: <MapPage />,\n"
        "    navigate: <NavigatePage />,\n"
        "    risk: <RiskAnalysisPage />,\n"
        "    admin: isAdmin ? <AdminPage /> : <MapPage />,\n"
        "  };\n"
        "  return <MainLayout activePage={safeActivePage}>{pageMap[safeActivePage]}</MainLayout>;\n"
        "}",
        language="javascript"
    ))

    flowables.append(h1("2. Global Session Management via `AuthContext.jsx`"))
    flowables.append(p(
        "User credentials and authentication states are distributed throughout the React component hierarchy using the React Context API (`AuthContext`). "
        "`AuthContext` exposes `user`, `login()`, `register()`, and `logout()`, maintaining state persistence across browser refreshes "
        "by storing tokens in `localStorage` under keys `saferoute_token` and `saferoute_session`."
    ))

    flowables.append(h1("3. Core Pages & Component Responsibilities"))
    flowables.append(p("The user interface is structured across four primary view screens:"))
    ui_headers = ["Page / Component", "Source File", "Primary User Capabilities & Features"]
    ui_data = [
        ["Interactive Map", "pages/MapPage.jsx", "Explore Nagpur blackspots, filter by risk tier, inspect reported hazards, toggle tile layers"],
        ["Safe Navigation", "pages/NavigatePage.jsx", "Search origin/destination, calculate and compare safe vs fast routes, live GPS turn lookahead"],
        ["Risk Analytics", "pages/RiskAnalysisPage.jsx", "Inspect statistical blackspot distributions via Recharts graphs, export CSV datasets"],
        ["Admin Console", "pages/AdminPage.jsx", "System statistics dashboard, activate/deactivate users, edit blackspots, resolve hazards"],
        ["Hazard Reporter", "components/ReportHazardModal.jsx", "Modal form with coordinate auto-fill to submit community roadway perils"],
        ["Proximity Banner", "components/ProximityAlertBanner.jsx", "Floating top alert warning drivers of impending blackspots within 500 meters"]
    ]
    flowables.append(create_table(ui_headers, ui_data, [100, 140, 270]))

    flowables.append(h1("4. The Unified API Client (`services/api.js`)"))
    flowables.append(p(
        "All network communication is centralized in `saferoute-ui/src/services/api.js`. The core `request()` helper transparently injects "
        "Bearer tokens into headers, dynamically determines the base API URL based on production vs development mode, and wraps requests in "
        "an `AbortController` timeout to prevent hanging UI states:"
    ))
    flowables.append(code_box(
        "// From api.js: Defensive Base URL Construction\n"
        "const configuredBackendUrl = import.meta.env.VITE_API_BASE_URL?.replace(/\\/$/, '');\n"
        "const API_BASE = configuredBackendUrl\n"
        "  ? `${configuredBackendUrl.replace(/\\/api$/, '')}/api`\n"
        "  : import.meta.env.DEV\n"
        "    ? 'http://localhost:8080/api'\n"
        "    : 'https://saferoute-backend-uzx3.onrender.com/api';",
        language="javascript"
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 13 evaluated the React 18 user interface. We explored its state-driven navigation paradigm, session handling via `AuthContext`, "
        "the functional responsibilities of its four core pages, and the defensive HTTP request pipeline in `api.js`.",
        [
            ["SPA (Single Page Application)", "A web app that dynamically rewrites the current page rather than loading entire new pages from a server."],
            ["React Context API", "React mechanism for passing data through the component tree without having to pass props down manually at every level."],
            ["AbortController", "A browser interface allowing JavaScript code to abort ongoing asynchronous web requests (enforcing timeouts)."],
            ["Role-Based Guard", "Client-side logic that restricts rendering of administrative components based on user role claims."],
            ["Vite", "A modern, lightning-fast frontend build tool that leverages native ES modules and fast Hot Module Replacement (HMR)."]
        ],
        [
            "Navigation uses component state switching rather than browser URL changes, preserving in-memory map state.",
            "Authentication context stores JWT tokens in browser `localStorage` and auto-restores sessions on page reload.",
            "`NavigatePage.jsx` renders both Safe (solid) and Fast (dashed) route polylines simultaneously.",
            "`api.js` automatically falls back to public OSRM routing if the primary ML backend times out."
        ],
        [
            "Why is state-driven page switching advantageous when working with complex geospatial map components?",
            "What security risks are associated with storing authentication tokens in `localStorage`?",
            "How does `useAuth()` enable child components to trigger global authentication actions like logout?",
            "Explain how the `AbortController` terminates an HTTP fetch request when the 90-second timeout expires.",
            "How does `AdminPage.jsx` handle access attempts from regular users who do not possess `admin` privileges?"
        ],
        [
            "What environment variable sets the backend API URL for production builds in `api.js`?",
            "Which React hook in `NavigatePage.jsx` triggers route recalculation?",
            "What library provides the UI iconography (Shield, Navigation, MapPin) in `NavigatePage.jsx`?",
            "Where in `App.jsx` is the client-side role guard `isAdmin` checked?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 14: LEAFLET & GEOSPATIAL MAP INTEGRATION
    # =========================================================================
    flowables.extend(chapter_banner(14, "Leaflet & Geospatial Map Integration"))

    flowables.append(p(
        "Geospatial visualization in SafeRoute AI is powered by <b>Leaflet 1.9</b> and <b>React-Leaflet</b>. Leaflet is the leading open-source "
        "JavaScript library for mobile-friendly interactive maps. This chapter breaks down how coordinates, raster tiles, and vector polylines "
        "are orchestrated on the user's screen."
    ))

    flowables.append(h1("1. Web Mapping Fundamentals: Web Mercator & Tile Sets"))
    flowables.append(p(
        "Digital web maps represent the spherical Earth on a 2D flat display using the <b>Web Mercator Projection (EPSG:3857)</b>. "
        "Rather than transmitting entire city maps as gigantic monolithic image files, web GIS systems divide the planet into a quadtree grid "
        "of 256x256 pixel image squares known as <b>Raster Map Tiles</b>. Leaflet dynamically loads only the specific tiles visible within "
        "the current browser viewport at the active zoom level."
    ))

    flowables.append(h2("Four Selectable Tile Layer Providers in `MapPage.jsx`"))
    flowables.append(p("SafeRoute AI allows motorists to toggle between four distinct cartographic basemaps:"))
    flowables.append(bullet("<b>1. OpenStreetMap Standard:</b> `https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png`. Community-driven cartography highlighting road names and landmarks."))
    flowables.append(bullet("<b>2. CartoDB Positron (Light Minimal):</b> `https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png`. Clean, subdued basemap ideal for daytime hazard contrast."))
    flowables.append(bullet("<b>3. CartoDB Dark Matter (Night Style):</b> `https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png`. High-contrast dark basemap reducing driver glare during nocturnal navigation."))
    flowables.append(bullet("<b>4. Esri World Imagery (Satellite):</b> `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}`. High-resolution orbital photography exposing physical road geometry."))

    flowables.append(h1("2. Vector Polylines & Dual Route Visualization"))
    flowables.append(p(
        "When `getSafeRoute()` returns coordinates from Flask, `NavigatePage.jsx` extracts two distinct coordinate arrays: `safeRoute` and `fastRoute`. "
        "These are rendered as vector <b>Polylines</b> layered directly onto the Leaflet canvas:"
    ))
    flowables.append(bullet("<b>Safe Route Polyline:</b> Solid emerald green (`#10b981`) or cyan (`#00e5a0`), rendered with an 8-pixel stroke width and a glowing semi-transparent buffer line. Signifies the safety-optimized trajectory avoiding blackspots."))
    flowables.append(bullet("<b>Fast Route Polyline:</b> Dashed amber (`#f59e0b`) or gray (`#64748b`), rendered with a 5-pixel stroke width and a `dashArray: '10, 10'`. Signifies the standard shortest-distance trajectory."))

    flowables.append(h1("3. Custom Animated DOM Markers & Fixes"))
    flowables.append(p(
        "Standard static Leaflet marker pins lack visual prominence during high-speed driving. SafeRoute AI replaces them with custom HTML/CSS "
        "elements using `L.divIcon()`:"
    ))
    flowables.append(bullet("<b>Start Marker (`createStartIcon`):</b> Glowing green circular beacon featuring a 2-second pulsating radial wave animation (`animation: ripple 2s infinite`)."))
    flowables.append(bullet("<b>Destination Marker (`createEndIcon`):</b> Teardrop red pin rotated at -45 degrees with an elevated drop shadow."))
    flowables.append(bullet("<b>User Live Location (`createUserIcon`):</b> Bright blue dot with a concentric pulsing radar ring tracking browser GPS."))
    flowables.append(bullet("<b>Blackspot Hazard Marker (`createBlackspotIcon`):</b> Dynamically colored based on risk tier (High: `#ef4444`, Medium: `#f59e0b`, Low: `#10b981`) with active ripple animations."))

    flowables.append(callout(
        "CRITICAL LEAFLET BUNDLER FIX IN VITE",
        "A notorious bug in React Leaflet occurs during production bundling: Leaflet's internal image asset loader fails to resolve default marker images, "
        "resulting in broken 404 image icons. In `NavigatePage.jsx` and `MapPage.jsx`, SafeRoute AI explicitly patches this by deleting "
        "`L.Icon.Default.prototype._getIconUrl` and overriding the URLs with absolute Unpkg CDN links.",
        kind='impl'
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 14 examined Leaflet geospatial mapping. We detailed the Web Mercator projection, raster tile streaming across four selectable cartographic "
        "providers, solid vs dashed polyline styling for route comparison, and custom animated DOM markers.",
        [
            ["EPSG:3857 (Web Mercator)", "The standard projected coordinate system used by web mapping applications (Google Maps, OSM, Leaflet)."],
            ["Raster Map Tile", "A 256x256 pixel image square representing a piece of the world at a specific zoom level."],
            ["Polyline", "A vector graphics element rendered on a map by connecting a sequence of geographic latitude/longitude vertices."],
            ["L.divIcon", "A Leaflet class enabling custom HTML elements and CSS animations to be used as map markers."],
            ["Geodesic Line", "The shortest path between two points on the curved surface of a mathematical ellipsoid."]
        ],
        [
            "Leaflet dynamically streams 256x256 map tiles based on the active viewport bounding box and zoom level.",
            "Motorists can choose between OpenStreetMap, CartoDB Light, CartoDB Dark, and Esri Satellite basemaps.",
            "Safe Route is styled as a prominent solid line; Fast Route is styled as a dashed comparative line.",
            "Production asset loading fixes guarantee marker images never encounter 404 errors."
        ],
        [
            "How does the Web Mercator projection distort geographical distances as one approaches the Earth's poles?",
            "What is the mathematical relationship between map zoom level $z$ and total tile count ($2^z \\times 2^z$)?",
            "Why are custom CSS `divIcon` markers superior to standard raster PNG images for dynamic vehicle tracking?",
            "How does `useMap()` in React-Leaflet allow child components to programmatic fly to coordinates (`map.flyTo()`)?",
            "What causes the infamous broken icon bug in Leaflet when bundled with modern tools like Vite or Webpack?"
        ],
        [
            "Which CSS animation is applied to Start and Blackspot markers in `NavigatePage.jsx`?",
            "What stroke color and dash array are configured for the Fast Route polyline in `NavigatePage.jsx`?",
            "What default center coordinates (latitude/longitude) and zoom level are used for Nagpur in `MapPage.jsx`?",
            "Where in `MapPage.jsx` is the layer toggle control implemented?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 15: DATABASE SCHEMA, JPA MAPPINGS & SQL
    # =========================================================================
    flowables.extend(chapter_banner(15, "Database Schema, JPA Mappings & SQL Queries"))

    flowables.append(p(
        "The persistence foundation of SafeRoute AI is an enterprise-grade <b>PostgreSQL 15+</b> relational database hosted on the "
        "<b>Supabase Cloud</b> platform (AWS Asia Pacific South 1 - Mumbai pooler). Managed via Spring Data JPA and Hibernate, "
        "the database enforces relational integrity, user security, and auditability."
    ))

    flowables.append(h1("1. Entity-Relationship (ER) Architecture"))
    flowables.append(p(
        "The schema centers around three primary relational entities: `User`, `ReportedHazard`, and `AccidentRecord`:"
    ))
    flowables.append(code_box(
        "+-----------------------+       1       +--------------------------+\n"
        "|         USERS         |---------------<|     REPORTED_HAZARDS     |\n"
        "+-----------------------+                +--------------------------+\n"
        "| PK  id (BIGINT)       |                | PK  id (BIGINT)          |\n"
        "|     name (VARCHAR)    |                |     latitude (FLOAT8)    |\n"
        "| UK  email (VARCHAR)   |                |     longitude (FLOAT8)   |\n"
        "|     password_hash     |                |     hazard_type (ENUM)   |\n"
        "|     role (VARCHAR)    |                |     severity (VARCHAR)   |\n"
        "|     active (BOOLEAN)  |                |     description (TEXT)   |\n"
        "|     created_at        |                | FK  reported_by_user_id  |\n"
        "+-----------------------+                |     upvotes (INT)        |\n"
        "                                         |     status (ENUM)        |\n"
        "+-------------------------------+        |     reported_at          |\n"
        "|       ACCIDENT_RECORDS        |        +--------------------------+\n"
        "+-------------------------------+\n"
        "| PK  id (BIGINT)               |\n"
        "|     latitude (FLOAT8)         |\n"
        "|     longitude (FLOAT8)        |\n"
        "|     severity (VARCHAR)        |\n"
        "|     time_of_day (VARCHAR)     |\n"
        "|     weather_condition (VAR)   |\n"
        "|     road_type (VARCHAR)       |\n"
        "|     traffic_density (VARCHAR) |\n"
        "|     historical_accident_count |\n"
        "|     location_name (VARCHAR)   |\n"
        "|     recorded_at (TIMESTAMP)   |\n"
        "+-------------------------------+",
        language="text"
    ))

    flowables.append(h1("2. Table Schemas & Jakarta Persistence Mappings"))
    flowables.append(h2("Table 1: `users`"))
    flowables.append(p("Stores administrative and driver credentials. Key constraints: `email` is enforced with a UNIQUE database constraint; `role` stores `ROLE_USER` or `ROLE_ADMIN`."))

    flowables.append(h2("Table 2: `reported_hazards`"))
    flowables.append(p("Stores crowdsourced community hazards. Connected via a foreign key `reported_by_user_id` mapped in JPA as a `@ManyToOne(fetch = FetchType.LAZY)` relationship. `hazard_type` is an enumerated string (`POTHOLE`, `ACCIDENT`, `WATERLOGGING`, `ROAD_CLOSURE`). `status` tracks `ACTIVE` versus `RESOLVED`."))

    flowables.append(h2("Table 3: `accident_records`"))
    flowables.append(p("Stores official municipal accident records and blackspots. Independent table managed primarily through administrative CRUD interfaces (`AdminController`)."))

    flowables.append(h1("3. Representative SQL Queries & Native Operations"))
    flowables.append(p(
        "Spring Data JPA repositories execute both derived object-oriented queries and optimized native PostgreSQL operations:"
    ))
    flowables.append(h2("A. Geospatial Bounding Box Range Query (`HazardRepository.java`)"))
    flowables.append(code_box(
        "-- Retrieves all active hazards within a driver's map viewport:\n"
        "SELECT * FROM reported_hazards\n"
        "WHERE status = 'ACTIVE'\n"
        "  AND latitude BETWEEN :minLat AND :maxLat\n"
        "  AND longitude BETWEEN :minLon AND :maxLon;",
        language="sql"
    ))
    flowables.append(h2("B. Administrative Crash Severity Aggregation (`AccidentRecordRepository.java`)"))
    flowables.append(code_box(
        "-- Computes total recorded accidents grouped by severity tier:\n"
        "SELECT severity, COUNT(*), SUM(historical_accident_count)\n"
        "FROM accident_records\n"
        "GROUP BY severity\n"
        "ORDER BY SUM(historical_accident_count) DESC;",
        language="sql"
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 15 examined database persistence in SafeRoute AI. We detailed the Supabase PostgreSQL setup, the Entity-Relationship data model, "
        "Jakarta Persistence `@Entity` mappings, relational foreign-key integrity, and representative spatial SQL queries.",
        [
            ["ACID Transactions", "Database guarantees: Atomicity, Consistency, Isolation, and Durability, ensuring reliable data transactions."],
            ["FetchType.LAZY", "JPA loading strategy where associated entities are loaded from the database only when explicitly accessed."],
            ["Foreign Key (FK)", "A column creating a link between data in two tables, enforcing referential integrity."],
            ["ddl-auto=update", "Hibernate property that automatically updates the database schema to match Java entity annotations."],
            ["Connection Pooler", "A database middleware service (Supabase pooler) managing reusable database connections to prevent exhaustion."]
        ],
        [
            "The database runs PostgreSQL 15+ hosted on Supabase in AWS Asia Pacific South 1.",
            "`users` and `reported_hazards` maintain a 1-to-many relationship via `reported_by_user_id`.",
            "`accident_records` stores historical blackspot logs and administrative safety statistics.",
            "Passwords are never stored in plaintext; only BCrypt hashes are persisted."
        ],
        [
            "Why is `FetchType.LAZY` preferred over `FetchType.EAGER` for the `@OneToMany` relationship on `User`?",
            "What potential danger arises from using `spring.jpa.hibernate.ddl-auto=update` in a high-volume production environment?",
            "How does Supabase's transaction connection pooler prevent database exhaustion during sudden traffic spikes?",
            "Why must floating-point coordinates (`latitude`, `longitude`) be indexed when scaling to millions of hazard reports?",
            "What is the difference between an enumerated string mapping (`EnumType.STRING`) and ordinal mapping (`EnumType.ORDINAL`)?"
        ],
        [
            "What is the exact database dialect specified in `application.properties`?",
            "Which Java class in `src/main/java/com/saferoute/project/model/` defines the `HazardType` enum?",
            "Where in `AccidentRecordRepository.java` is the native SQL query for top accident locations defined?",
            "What default value is assigned to the `active` column in the `User` entity?"
        ]
    ))
    flowables.append(PageBreak())

    return flowables
