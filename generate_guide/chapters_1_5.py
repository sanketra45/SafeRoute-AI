"""
SafeRoute AI Study Guide - Chapters 1 to 5
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, USABLE_WIDTH, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT,
    p, bullet, num_item, h1, h2, h3, chapter_banner, callout, code_box,
    formula_box, create_table, chapter_summary_section
)

def get_chapters_1_5():
    flowables = []

    # =========================================================================
    # CHAPTER 1: PROJECT INTRODUCTION
    # =========================================================================
    flowables.extend(chapter_banner(1, "Project Introduction & Foundational Concepts"))

    flowables.append(p(
        "<b>SafeRoute AI</b> is an intelligent, multi-tier decision-support navigation system engineered to predict road accident "
        "risks and recommend safety-optimized driving trajectories. Traditional consumer navigation applications—such as Google Maps, "
        "Apple Maps, and Waze—primarily solve a single-objective optimization problem: minimizing transit duration or travel distance. "
        "While highly effective for computational throughput and traffic avoidance, these systems inherently treat all road segments "
        "with equivalent safety metrics. Consequently, drivers are frequently routed through hazardous intersections, poorly illuminated "
        "arterials, or known historical accident blackspots simply because that path saves a nominal two minutes. SafeRoute AI bridges "
        "this critical safety gap by introducing an AI-powered road risk layer into spatial pathfinding."
    ))

    flowables.append(h1("1. Problem Statement & Motivation"))
    flowables.append(p(
        "According to global reports from the World Health Organization (WHO) and the Ministry of Road Transport and Highways (MoRTH), "
        "India accounts for over 11% of global road fatalities despite owning only 1% of the world's vehicular fleet. A disproportionate "
        "majority of urban collisions occur at recurring geographical clusters known as <b>Accident Blackspots</b>—intersections and corridors "
        "characterized by geometric deficiencies, high pedestrian-vehicle conflict points, or inadequate signage. "
        "In rapidly expanding tier-2 urban centers like <b>Nagpur, Maharashtra</b>, infrastructural development often lags behind vehicular growth, "
        "leading to severe congestion and localized hazard zones."
    ))
    flowables.append(p(
        "The fundamental motivation of SafeRoute AI is to transition navigation systems from purely <i>reactive convenience tools</i> to "
        "<i>proactive safety decision-support systems</i>. By analyzing spatial accident history, structural road attributes, and real-time environmental "
        "variables, SafeRoute AI empowers motorists to make conscious trade-offs between journey duration and personal safety."
    ))

    flowables.append(h1("2. Project Objectives"))
    flowables.append(p("The SafeRoute AI platform was engineered to achieve six core technical objectives:"))
    flowables.append(num_item(1, "<b>Accident Risk Classification:</b> Develop a machine learning classification engine capable of estimating categorical accident risk (High, Medium, Low) for specific road coordinates based on time, weather, road classification, and traffic density."))
    flowables.append(num_item(2, "<b>Safety-Weighted Route Synthesis:</b> Implement an augmented A* graph search algorithm that integrates physical segment length with dynamic safety penalties derived from road geometry and blackspot proximity."))
    flowables.append(num_item(3, "<b>Accident Blackspot Spatial Indexing:</b> Construct a high-performance geospatial spatial query system utilizing KD-Trees to identify historical hazard zones within a critical 250-meter perimeter."))
    flowables.append(num_item(4, "<b>Resource-Constrained Graph Tiling:</b> Partition urban road networks into lazily loaded, overlapping GraphML tiles to enable pathfinding on low-memory cloud instances (such as Render 512MB RAM tiers)."))
    flowables.append(num_item(5, "<b>Community Hazard Crowdsourcing:</b> Provide authenticated motorists with mechanisms to report localized roadway perils (potholes, waterlogging, accidents) with real-time WebSocket distribution."))
    flowables.append(num_item(6, "<b>Dual-Route Comparison:</b> Provide an intuitive visual interface contrasting the standard 'Fastest Route' against the 'Safest Route', exposing transparent risk-reduction percentages."))

    flowables.append(h1("3. Existing Systems vs. Proposed SafeRoute AI"))
    flowables.append(p(
        "To appreciate the technical merits of SafeRoute AI, consider how existing navigation systems compare against the proposed architecture:"
    ))

    comp_headers = ["Evaluation Metric", "Commercial Navigation (Google Maps, Waze)", "SafeRoute AI Proposed System"]
    comp_data = [
        ["Primary Routing Objective", "Travel time minimization ($f(t)$) or Euclidean distance", "Multi-objective: Distance + Historical Safety Penalty"],
        ["Accident Blackspot Awareness", "None; routes drivers directly through high-fatality junctions", "Active: Integrates 20 verified Nagpur blackspot clusters"],
        ["Risk Penalty Formulation", "Absent; road segments treated with uniform safety weight", "Dynamic penalty: $\\text{Cost} = L \\times (1 + 1.5C) + 500 \\times R_{dyn}$"],
        ["Microservice Decoupling", "Monolithic/Proprietary closed cloud infrastructure", "Decoupled: React 18 GIS, Spring Boot 3 backend, Flask ML"],
        ["Community Moderation", "Automated crowd reports with commercial opacity", "Role-based verification with Admin moderation & live status"],
        ["Memory Optimization", "Requires massive cloud clusters to host road graphs", "Lazy 16-tile spatial partitioning with LRU cache bounds"]
    ]
    flowables.append(create_table(comp_headers, comp_data, [100, 205, 205]))

    flowables.append(h1("4. Project Scope, Limitations & Future Scope"))
    flowables.append(p(
        "<b>Current Scope:</b> The geographical boundary of SafeRoute AI encompasses metropolitan Nagpur, bounded strictly within coordinates "
        "<b>21.06°N to 21.23°N Latitude</b> and <b>79.00°E to 79.18°E Longitude</b>. The machine learning pipeline trains on 20 independently "
        "verified historical blackspot records compiled from regional traffic documentation."
    ))
    flowables.append(callout(
        "ACADEMIC & PRODUCTION BOUNDARY ACKNOWLEDGMENT",
        "SafeRoute AI is an educational prototype and decision-support tool. It does NOT guarantee accident-free transit, nor does it control "
        "vehicular braking or steering. The ML training dataset of 20 canonical blackspots demonstrates algorithm feasibility; true production "
        "deployment requires scaling to tens of thousands of historical police First Information Reports (FIRs).",
        kind='warn'
    ))
    flowables.append(p(
        "<b>Future Enhancements:</b> Incorporating live computer-vision edge streams from dashcams, multi-city automated OSMnx graph streaming, "
        "and integration with municipal traffic signal controllers (SCATS/ITMS)."
    ))

    flowables.append(h1("5. 60-Second Examiner Elevator Pitch"))
    flowables.append(callout(
        "EXAMINER PRESENTATION SCRIPT (MEMORIZE FOR VIVA)",
        "\"SafeRoute AI is an intelligent road-safety navigation platform developed specifically for Nagpur's urban network. While commercial apps "
        "like Google Maps only optimize for the fastest route—frequently sending motorists through hazardous, accident-prone intersections—SafeRoute AI "
        "implements a multi-objective safety-weighted A* algorithm. Our system decouples into a React Leaflet frontend, a Java 17 Spring Boot enterprise "
        "backend with Supabase PostgreSQL, and a Python Flask ML microservice. The ML service uses a Random Forest classifier to categorize road risk "
        "into Low, Medium, and High based on time, weather, road class, and historical accident records. Furthermore, to overcome cloud memory limits "
        "on Render, we designed a lazy 16-tile GraphML spatial partitioning subsystem with LRU caching. Users can compare fastest versus safest routes, "
        "receive proximity warnings for blackspots, and crowdsource road hazards, while administrators manage safety data via role-based access control.\"",
        kind='impl'
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 1 established the operational imperative for road safety navigation. Standard systems optimize solely for time, creating a blind spot "
        "for historical hazard zones. SafeRoute AI introduces an integrated safety-penalty model, combining machine learning risk classification with "
        "spatial graph algorithms over Nagpur's metropolitan road network.",
        [
            ["Accident Blackspot", "A geographical road segment or junction exhibiting a statistically high frequency of severe collisions."],
            ["Multi-Objective Routing", "Pathfinding optimization that balances conflicting goals—specifically travel distance versus cumulative risk."],
            ["Decision-Support System", "A computational system that advises human decision-makers without autonomously overriding human action."],
            ["Spatial Bounding Box", "A geographical perimeter defined by minimum and maximum latitude and longitude coordinates."],
            ["Lazy Tile Routing", "An on-demand graph loading architecture that splits large road networks into discrete sub-graphs."]
        ],
        [
            "Commercial navigation tools solve single-objective shortest/fastest paths, completely ignoring historical blackspot data.",
            "SafeRoute AI targets Nagpur city within a 4x4 coordinate bounding box (21.06°N-21.23°N, 79.00°E-79.18°E).",
            "The architecture balances travel distance and safety penalties using a calibrated factor of 500.",
            "SafeRoute AI is explicitly a decision-support prototype, not an autonomous collision prevention system."
        ],
        [
            "Why is travel time alone an insufficient objective function for urban navigation systems?",
            "Explain the difference between a single-objective shortest path problem and a multi-objective Pareto-optimal route.",
            "What criteria define an accident blackspot under regional transport ministry standards?",
            "How does spatial partitioning mitigate RAM limitations during large-scale graph analysis?",
            "What ethical and legal disclaimers must accompany an AI-driven safety recommendation engine?"
        ],
        [
            "What are the exact geographical bounding box coordinates configured for Nagpur in `tile_router.py`?",
            "How many canonical accident records exist in the project's primary dataset (`nagpur_accident_dataset.csv`)?",
            "Where in the codebase is the 500-point safety penalty constant defined?",
            "What fallback mechanism does SafeRoute AI provide if the Python Flask ML service is completely offline?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 2: COMPLETE SYSTEM ARCHITECTURE
    # =========================================================================
    flowables.extend(chapter_banner(2, "Complete System Architecture & Inter-Service Flows"))

    flowables.append(p(
        "SafeRoute AI employs a modern, decoupled <b>3-tier microservice architecture</b>. In contrast to monolithic architectures where the "
        "user interface, relational persistence, spatial routing, and statistical learning run in a single process, SafeRoute AI isolates "
        "concerns across dedicated runtime environments: React 18 in the browser, Java 17 Spring Boot for enterprise security and data integrity, "
        "and Python 3.11 for numerical machine learning and graph traversal."
    ))

    flowables.append(h1("1. Architectural Tier Breakdown"))
    arch_table_headers = ["Architecture Tier", "Runtime & Framework", "Primary Responsibilities", "Communication Protocol"]
    arch_table_data = [
        ["Presentation Layer (UI)", "React 18, Vite 5, Leaflet, Tailwind CSS", "Map rendering, user interaction, route polyline visualization, GPS tracking", "HTTPS / JSON REST to Spring Boot & Flask"],
        ["Application Gateway / Backend", "Java 17, Spring Boot 3.4.6, Spring Security, JPA", "Authentication (JWT), user management, hazard persistence, ML proxying, WebSockets", "HTTP REST, JDBC Pooler, STOMP WebSockets"],
        ["Intelligence & Routing Tier", "Python 3.11, Flask, NetworkX, scikit-learn", "Random Forest risk inference, A* graph search, lazy tile assembly, KD-Tree blackspots", "HTTP JSON REST (Gunicorn WSGI)"],
        ["Relational Persistence Tier", "PostgreSQL 15+ (Hosted on Supabase Cloud)", "ACID storage of user credentials, reported hazards, and blackspot records", "PostgreSQL Wire Protocol over SSL (Port 5432)"],
        ["External Spatial Services", "Photon Geocoding (Komoot) & Public OSRM", "Geographical address search autocompletion and routing emergency fallback", "Public HTTPS REST"]
    ]
    flowables.append(create_table(arch_table_headers, arch_table_data, [100, 115, 180, 115]))

    flowables.append(h1("2. Comprehensive Request Execution Flows"))
    flowables.append(p(
        "Understanding how data traverses service boundaries is paramount for system maintenance and viva defense. Below are the verified "
        "execution traces for the two most critical operational pipelines:"
    ))

    flowables.append(h2("Flow A: End-to-End Safe Route Calculation Pipeline"))
    flowables.append(p(
        "1. <b>User Interaction:</b> The user enters origin and destination addresses in `NavigatePage.jsx`. The frontend calls the backend proxy "
        "`/api/ml/geocode?q=...` which queries the Komoot Photon geocoding service to retrieve exact WGS84 coordinates.<br/>"
        "2. <b>Route Request Dispatch:</b> When the user clicks 'Find Safe Route', `services/api.js:getSafeRoute()` issues an authenticated "
        "`POST /api/safe-route` request to the Spring Boot backend, carrying origin and destination coordinates.<br/>"
        "3. <b>Spring Boot Delegation:</b> `RoutingController` receives the request, verifies the Bearer JWT token, and delegates to `MlService.java`. "
        "`MlService` utilizes a dedicated `mlRestTemplate` (configured with a 10s connect timeout and a 90s read timeout) to issue a `POST /safe-route` "
        "to the Python Flask microservice.<br/>"
        "4. <b>Coordinate Snapping:</b> Flask's `safe_route()` handler checks if lazy tiles are active (`tile_router.py`). It identifies the bounding box "
        "enclosing origin and destination, loads the necessary spatial GraphML tiles into memory, and snaps both GPS coordinates to the nearest network nodes.<br/>"
        "5. <b>Dual A* Pathfinding:</b> The engine runs two A* passes: one with `risk_penalty = 0` (Fastest Route) and one with `risk_penalty = 500` (Safest Route).<br/>"
        "6. <b>Response Assembly:</b> Flask computes cumulative distances, average risks, and risk-reduction percentages, returning coordinates as JSON.<br/>"
        "7. <b>Visual Polyline Rendering:</b> Spring Boot proxies the payload back to React, which renders the Safe Route in solid emerald/blue and the Fast Route "
        "in dashed amber."
    ))

    flowables.append(h2("Flow B: Emergency Public OSRM Fallback Mechanism"))
    flowables.append(p(
        "Because the Python ML service operates on cloud instances subject to cold starts (such as Render Free Tier) or potential tile snapping errors, "
        "`NavigatePage.jsx` implements an automatic client-side fallback. If the Spring Boot or Flask `/safe-route` endpoint throws an exception "
        "or exceeds 90 seconds, the frontend catches the error and immediately queries the public Open Source Routing Machine (`router.project-osrm.org`). "
        "This returns a functional navigation polyline, preventing total application failure while notifying the user that risk analysis is currently degraded."
    ))

    flowables.append(h1("3. Local vs. Production Network Communication"))
    flowables.append(p(
        "A common point of confusion during project defense is how services locate each other across environments. SafeRoute AI strictly decouples "
        "service addresses via environment variables:"
    ))
    flowables.append(bullet("<b>Local Environment:</b> Vite dev server runs on `http://localhost:5173`. Spring Boot runs on `http://localhost:8080`. Python Flask runs on `http://localhost:5001`. Vite proxies `/api` and `/ml` calls directly to eliminate local browser CORS preflight restrictions."))
    flowables.append(bullet("<b>Production Cloud Environment:</b> The React SPA is deployed statically to Vercel (`https://safe-route-ai-tau.vercel.app`). Spring Boot runs as a Docker container on Render (`https://saferoute-backend-uzx3.onrender.com`). Python Flask runs as a separate Render Docker service (`https://saferoute-ml.onrender.com`). Browser cross-origin calls are mediated via Spring Boot's `AppConfig.corsConfigurationSource()` which explicitly whitelists the Vercel production origin."))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 2 decomposed SafeRoute AI into four distinct layers: React GIS UI, Spring Boot application gateway, Python Flask ML service, and "
        "Supabase PostgreSQL. We traced the complete route calculation pipeline from address autocomplete to dual A* graph search, and examined "
        "the client-side OSRM fallback mechanism that guarantees navigation reliability.",
        [
            ["Microservices", "An architectural style where independent, modular services communicate over lightweight network protocols."],
            ["Application Gateway", "A server component (Spring Boot) acting as a single entry point for client requests, enforcing auth and routing."],
            ["OSRM Fallback", "A secondary pathfinding mechanism queried via public HTTP APIs when internal ML services encounter timeouts."],
            ["Cold Start", "The latency delay incurred when an idle serverless or cloud container (e.g. Render) initializes on demand."],
            ["CORS Whitelisting", "Security protocol allowing web browsers to make requests to domains other than the one serving the frontend."]
        ],
        [
            "The architecture cleanly decouples UI rendering, enterprise business logic, and spatial graph algorithms.",
            "Spring Boot acts as an authenticated security gateway between the public internet and the internal Flask ML engine.",
            "Communication between Spring Boot and Flask uses a specialized `mlRestTemplate` with an extended 90-second read timeout.",
            "OSRM fallback ensures the driver always receives a routable polyline even during complete ML microservice outages."
        ],
        [
            "What architectural advantages does a 3-tier microservice model offer over a monolithic Spring Boot application?",
            "Explain how the `AbortController` in `saferoute-ui/src/services/api.js` prevents hanging HTTP network requests.",
            "Why is the read timeout configured to 90 seconds for ML service calls while other services use 15 seconds?",
            "How does the browser handle Cross-Origin Resource Sharing (CORS) preflight `OPTIONS` requests in this project?",
            "Under what conditions does the frontend trigger the public OSRM fallback engine?"
        ],
        [
            "Which class and method in the Java backend executes the HTTP dispatch to Flask's `/safe-route` endpoint?",
            "What environment variable in `saferoute-ui` defines the deployed Spring Boot backend URL in production?",
            "What exact JSON payload does `RoutingController` receive from the frontend during a route request?",
            "How does `SecurityConfig.java` ensure that CORS preflight requests bypass JWT authentication checks?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 3: TECHNOLOGY STACK
    # =========================================================================
    flowables.extend(chapter_banner(3, "Comprehensive Technology Stack Analysis"))

    flowables.append(p(
        "Every technology present in SafeRoute AI was selected to solve a concrete engineering challenge. This chapter provides a rigorous "
        "justification, functional overview, and integration analysis for all 18 tools and libraries utilized across the codebase."
    ))

    tech_headers = ["Technology", "Category", "Role in SafeRoute AI", "Problem Solved & Inter-Service Connection"]
    tech_data = [
        ["Java 17 (LTS)", "Core Language", "Backend execution engine", "Type safety, memory management, high-throughput enterprise APIs"],
        ["Spring Boot 3.4.6", "Enterprise Framework", "REST Gateway, IoC, Security", "Rapid API creation, DI wiring, JPA persistence orchestration"],
        ["Spring Data JPA / Hibernate", "ORM / Persistence", "Database abstraction layer", "Translates Java entities (User, Hazard) to PostgreSQL SQL queries"],
        ["PostgreSQL (Supabase)", "RDBMS Database", "Relational persistence store", "ACID transactions, geospatial bounding box filtering, user management"],
        ["Spring Security 6 & JJWT", "Security / Auth", "Stateless authorization", "BCrypt password hashing, Bearer JWT validation, role-based guards"],
        ["Python 3.11 / 3.14", "Core Language", "Data Science & Routing runtime", "Rich scientific ecosystem (NumPy, SciPy, NetworkX, Pandas)"],
        ["Flask 3.x & Gunicorn", "WSGI Web Server", "ML microservice REST API", "Lightweight HTTP endpoints serving model predictions and A* routes"],
        ["Scikit-Learn 1.8", "Machine Learning", "Model training & inference", "Implements RandomForestClassifier, LabelEncoder, and stratified split"],
        ["NetworkX 3.6 & OSMnx", "Graph Theory / GIS", "Road graph representation", "MultiDiGraph structures, edge risk annotations, A* algorithm"],
        ["React 18 & Vite 5", "Frontend SPA", "User interface framework", "Component state management, fast HMR bundling, interactive UX"],
        ["Leaflet & React-Leaflet", "Web GIS Engine", "Interactive map rendering", "Renders OpenStreetMap raster tiles, route polylines, and pulsing pins"],
        ["Docker & Multi-Stage", "DevOps / Packaging", "Containerization engine", "Reproducible builds, pre-generating GraphML tiles during image build"],
        ["Render & Vercel", "Cloud Deployment", "PaaS hosting platforms", "Vercel hosts static React UI; Render hosts Dockerized Spring & Flask"],
        ["Git & GitHub", "Version Control", "Source code management", "Traces revision history, issue management, and team collaboration"],
        ["Photon (Komoot API)", "External Spatial", "Address geocoding proxy", "Converts textual place queries to latitude/longitude coordinates"],
        ["Public OSRM Demo", "External Spatial", "Pathfinding fallback", "Provides basic driving directions if internal ML service is unavailable"],
        ["TomTom Flow API", "External Spatial (Partial)", "Live traffic flow client", "Spring Boot proxy with mock fallback when API keys are absent"],
        ["OpenWeatherMap API", "External Spatial (Partial)", "Live weather client", "Spring Boot proxy with mock fallback when API keys are absent"]
    ]
    flowables.append(create_table(tech_headers, tech_data, [85, 95, 125, 205]))

    flowables.append(Spacer(1, 10))
    flowables.append(h1("Deep-Dive: Why Python for ML and Java for Enterprise Backend?"))
    flowables.append(p(
        "A classic examiner question is: <i>'Why did you divide your backend into both Java Spring Boot and Python Flask instead of writing "
        "the entire project in a single language?'</i>"
    ))
    flowables.append(p(
        "<b>The Engineering Justification:</b> This design reflects the principle of <b>polyglot microservices</b>. Python is the undisputed "
        "leader in scientific computing and geospatial network analysis. Libraries like `osmnx`, `networkx`, `scikit-learn`, and `scipy.spatial.cKDTree` "
        "have highly optimized C/Fortran backends that allow manipulating massive road graphs and machine learning ensembles with minimal lines of code. "
        "Attempting to implement complex spatial graph pathfinding or Random Forest inference natively in Java would require re-inventing the wheel "
        "or relying on fragmented, immature third-party libraries."
    ))
    flowables.append(p(
        "Conversely, Java with Spring Boot provides unmatched robustness for enterprise security, compile-time type safety, declarative transaction "
        "management, role-based endpoint authorization, and production thread pooling. By separating them into specialized microservices connected via "
        "standard JSON REST APIs, the system achieves maximum computational efficiency in both domains without compromising architectural clean separation."
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 3 analyzed the complete 18-technology stack powering SafeRoute AI. We evaluated the technical rationale for pairing Java 17 and "
        "Spring Boot with Python 3.11, NetworkX, and React 18, and clarified the operational boundary between internal services and external "
        "dependencies like Photon and OSRM.",
        [
            ["Polyglot Architecture", "Developing distinct system components in different programming languages tailored to their domain."],
            ["Inversion of Control (IoC)", "Design principle where the framework manages object creation and dependency lifecycles."],
            ["ORM (Object-Relational Mapping)", "Software technique that bridges object-oriented code entities with relational database tables."],
            ["MultiDiGraph", "A graph data structure allowing multiple directed edges between the same pair of nodes (crucial for road networks)."],
            ["WSGI (Web Server Gateway Interface)", "The standard interface between Python web applications and web servers like Gunicorn."]
        ],
        [
            "Java Spring Boot manages client authentication, data validation, and relational persistence with PostgreSQL.",
            "Python Flask manages high-intensity spatial graph search (NetworkX) and statistical inference (scikit-learn).",
            "Supabase hosts PostgreSQL via a pooled connection URL configured with `sslmode=require`.",
            "Vercel hosts the static React SPA; Render hosts both Spring Boot and Python Flask as Docker containers."
        ],
        [
            "Why is a multi-stage Docker build essential for the Java Spring Boot service?",
            "What role does `joblib` play in serializing scikit-learn models compared to standard Python `pickle`?",
            "Explain how Hibernate's `ddl-auto=update` functions in a cloud PostgreSQL deployment.",
            "Why does a road network require a `MultiDiGraph` rather than a simple directed graph?",
            "What are the security implications of storing JWT tokens in browser `localStorage`?"
        ],
        [
            "Which dependency in `pom.xml` provides JWT generation and validation capabilities?",
            "Where in `MlService/requirements.txt` are the core geospatial libraries defined?",
            "What specific Gunicorn worker and thread configuration is executed in `MlService/Dockerfile`?",
            "How does `AppConfig.java` configure the CORS allowed origins dynamically?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 4: MACHINE LEARNING FUNDAMENTALS
    # =========================================================================
    flowables.extend(chapter_banner(4, "Machine Learning Fundamentals & Concepts"))

    flowables.append(p(
        "Machine Learning (ML) is the subfield of Artificial Intelligence (AI) dedicated to constructing mathematical algorithms that "
        "learn patterns from empirical data rather than relying exclusively on statically coded rule engines. To understand how SafeRoute AI "
        "categorizes roadway hazards, one must first grasp the hierarchical taxonomy of intelligent systems and core modeling paradigms."
    ))

    flowables.append(h1("1. AI vs. Machine Learning vs. Deep Learning"))
    flowables.append(bullet("<b>Artificial Intelligence (AI):</b> The broad overarching science of creating machines capable of mimicking human cognitive functions (e.g., pathfinding, logic, heuristics, natural language)."))
    flowables.append(bullet("<b>Machine Learning (ML):</b> A specialized branch of AI where statistical models automatically improve their performance on a specific task through exposure to training data (e.g., Random Forests, Support Vector Machines)."))
    flowables.append(bullet("<b>Deep Learning (DL):</b> A specialized sub-branch of ML utilizing multi-layered artificial neural networks capable of learning hierarchical feature representations directly from raw, unstructured data (e.g., CNNs for imagery, Transformers for LLMs)."))

    flowables.append(h1("2. Supervised Learning: Classification vs. Regression"))
    flowables.append(p(
        "SafeRoute AI operates within the paradigm of <b>Supervised Machine Learning</b>. In supervised learning, the training algorithm is provided "
        "with an input feature matrix $\\mathbf{X}$ paired with a known ground-truth label vector $\\mathbf{y}$. The algorithm's objective is to "
        "learn an approximation function $f(\\mathbf{X}) \\approx \\mathbf{y}$ that generalizes accurately to unseen test instances."
    ))
    flowables.append(p(
        "Supervised learning is bifurcated based on the mathematical nature of the target variable:"
    ))
    flowables.append(bullet("<b>Regression:</b> Predicts a continuous numerical value (e.g., predicting the exact probability of an accident as a decimal like 0.742, or predicting vehicular speed in km/h)."))
    flowables.append(bullet("<b>Classification:</b> Predicts a discrete categorical class label (e.g., predicting whether an intersection's risk is <b>High</b>, <b>Medium</b>, or <b>Low</b>)."))
    flowables.append(callout(
        "WHY SAFEROUTE AI CHOOSES CLASSIFICATION OVER REGRESSION",
        "In practical road navigation, motorists and municipal authorities require actionable categorical tiers (High, Medium, Low) "
        "rather than noisy continuous decimals. Given that historical police records report accidents as discrete event counts, framing risk prediction "
        "as a 3-class classification problem prevents false mathematical precision while yielding clear decision thresholds for routing penalties.",
        kind='important'
    ))

    flowables.append(h1("3. Feature Engineering & Preprocessing Lifecycle"))
    flowables.append(p(
        "Real-world datasets cannot be directly ingested into machine learning algorithms without rigorous data hygiene and mathematical transformation. "
        "The standard machine learning data preparation pipeline consists of four sequential stages:"
    ))

    flowables.append(h2("Stage A: Data Cleaning & Deduplication"))
    flowables.append(p(
        "Raw datasets frequently contain duplicate records, corrupted coordinates, or conflicting entries. In `ml_model.py`, the cleaning function "
        "drops exact duplicate rows, strictly validates that latitudes fall within $[-90, 90]$ and longitudes within $[-180, 180]$, and enforces that "
        "unique record IDs do not map to conflicting attribute data."
    ))

    flowables.append(h2("Stage B: Categorical Feature Encoding"))
    flowables.append(p(
        "Machine learning algorithms operate exclusively on numerical vectors. Categorical strings such as weather conditions (`Rain`, `Clear`, `Fog`) "
        "or road types (`Junction`, `Highway`) must be mapped to numbers. SafeRoute AI utilizes <b>Label Encoding</b>, mapping each unique categorical string "
        "to a zero-indexed integer ($0, 1, 2, \\dots, k-1$)."
    ))

    flowables.append(h2("Stage C: Domain-Specific Feature Extraction"))
    flowables.append(p(
        "Raw features can be enhanced by deriving new mathematical indicators that encapsulate real-world physical phenomena. In `ml_model.py`, three "
        "binary flags are engineered directly from time and weather attributes:"
    ))
    flowables.append(formula_box(
        "\\text{is\\_night} = (\\text{hour} \\ge 20) \\lor (\\text{hour} \\le 5)\n"
        "\\text{is\\_peak} = (8 \\le \\text{hour} \\le 10) \\lor (17 \\le \\text{hour} \\le 20)\n"
        "\\text{is\\_bad\\_weather} = \\text{weather} \\in [\\text{'Rain'}, \\text{'Fog'}, \\text{'Haze'}]",
        "Feature engineering formulas applied during model training and real-time inference."
    ))

    flowables.append(h2("Stage D: Stratified Train-Test Splitting"))
    flowables.append(p(
        "To evaluate whether an algorithm has truly learned underlying patterns or merely memorized the inputs, the dataset is split into two disjoint sets: "
        "a <b>Training Set (75%)</b> used to adjust internal model parameters, and a <b>Testing Set (25%)</b> held out for impartial evaluation. "
        "SafeRoute AI employs <b>Stratified Sampling</b>, guaranteeing that the proportion of High, Medium, and Low risk classes remains identical "
        "across both splits."
    ))

    flowables.append(h1("4. Model Evaluation Metrics & The Bias-Variance Tradeoff"))
    flowables.append(p(
        "To measure classification efficacy, scikit-learn computes four foundational metrics derived from a Confusion Matrix:"
    ))
    flowables.append(bullet("<b>Accuracy:</b> The ratio of correctly predicted instances over total instances: $\\text{Accuracy} = \\frac{TP + TN}{TP + TN + FP + FN}$."))
    flowables.append(bullet("<b>Precision:</b> The ratio of true positive predictions over all positive predictions made: $\\text{Precision} = \\frac{TP}{TP + FP}$."))
    flowables.append(bullet("<b>Recall (Sensitivity):</b> The ratio of true positives detected over all actual positives in the dataset: $\\text{Recall} = \\frac{TP}{TP + FN}$."))
    flowables.append(bullet("<b>F1-Score:</b> The harmonic mean of precision and recall: $\\text{F1} = 2 \\times \\frac{\\text{Precision} \\times \\text{Recall}}{\\text{Precision} + \\text{Recall}}$."))

    flowables.append(h2("The Bias-Variance Tradeoff (Overfitting vs. Underfitting)"))
    flowables.append(p(
        "<b>Underfitting (High Bias):</b> Occurs when an algorithm is too simplistic to capture the underlying structure of the data, resulting in poor "
        "accuracy on both training and test sets.<br/>"
        "<b>Overfitting (High Variance):</b> Occurs when an algorithm learns noise and idiosyncratic outliers in the training data, achieving 100% "
        "training accuracy but failing drastically on unseen test data.<br/>"
        "SafeRoute AI mitigates overfitting by deploying an ensemble <b>Random Forest</b> with depth limits (`max_depth=10`) and minimum sample splits."
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 4 established the theoretical bedrock of machine learning. We examined supervised classification, feature preprocessing, label encoding, "
        "domain feature engineering, stratified dataset splitting, and the critical evaluation metrics used to detect overfitting.",
        [
            ["Supervised Learning", "Machine learning paradigm where models learn from input features paired with ground-truth target labels."],
            ["Label Encoding", "Transforming categorical text strings into ordinal integer sequences (e.g., Low=0, Medium=1, High=2)."],
            ["Stratified Sampling", "Dataset partitioning technique that preserves the percentage distribution of target classes across splits."],
            ["Overfitting", "A modeling error where an algorithm memorizes training samples and fails to generalize to unseen test instances."],
            ["Confusion Matrix", "A tabular cross-tabulation comparing actual target values against model predictions."]
        ],
        [
            "SafeRoute AI formulates accident risk as a 3-class classification problem (High, Medium, Low).",
            "Domain feature engineering creates binary flags: `is_night`, `is_peak`, and `is_bad_weather`.",
            "LabelEncoders must be saved to disk alongside the model to guarantee identical numerical mappings at runtime.",
            "Stratified train-test splitting ensures class balance across small training datasets."
        ],
        [
            "Why is classification preferred over continuous regression for navigation risk penalties?",
            "What mathematical issue arises if a categorical feature is encoded with arbitrary integers without checking ordinarity?",
            "Explain the difference between Precision and Recall in the context of predicting dangerous road blackspots.",
            "Why is the harmonic mean used in the F1-Score rather than a simple arithmetic average?",
            "How does stratified sampling prevent statistical distortion when dealing with imbalanced target classes?"
        ],
        [
            "What exact train/test split percentage is hardcoded in `MlService/ml_model.py`?",
            "What random seed is passed to `train_test_split()` to ensure deterministic reproducibility?",
            "Which three weather conditions trigger the `is_bad_weather = 1` feature in `ml_model.py`?",
            "What four `joblib` encoder files are saved alongside `model.pkl` upon training completion?"
        ]
    ))
    flowables.append(PageBreak())

    # =========================================================================
    # CHAPTER 5: RANDOM FOREST ALGORITHM & MODEL TRAINING
    # =========================================================================
    flowables.extend(chapter_banner(5, "Random Forest Algorithm & Model Training Deep-Dive"))

    flowables.append(p(
        "The core predictive component of SafeRoute AI is an ensemble <b>Random Forest Classifier</b>. Developed by Leo Breiman and Adele Cutler, "
        "Random Forest is one of the most robust, versatile, and interpretable machine learning algorithms in modern applied computer science. "
        "To comprehend how a Random Forest functions, one must first dissect the mechanics of individual <b>Decision Trees</b>."
    ))

    flowables.append(h1("1. How Decision Trees Work"))
    flowables.append(p(
        "A Decision Tree is a non-parametric supervised learning algorithm that partitions data into progressively purer subsets by applying a sequence "
        "of binary threshold rules. A decision tree consists of:"
    ))
    flowables.append(bullet("<b>Root Node:</b> The topmost node containing the complete dataset, evaluated on the single most predictive feature split."))
    flowables.append(bullet("<b>Internal Decision Nodes:</b> Intermediate nodes where features are split based on mathematical purity criteria."))
    flowables.append(bullet("<b>Leaf Nodes:</b> Terminal nodes that output the final predicted class probability or majority vote."))

    flowables.append(p(
        "To select the optimal feature and numerical threshold at each split, the algorithm calculates <b>Gini Impurity</b>:"
    ))
    flowables.append(formula_box(
        "I_G(p) = 1 - \\sum_{i=1}^{C} p_i^2",
        "Gini Impurity formula for C classes, where p_i is the proportion of samples belonging to class i."
    ))
    flowables.append(p(
        "A node is 'pure' ($I_G = 0$) when all samples within it belong to the exact same class. At every node, the tree evaluates all candidate "
        "features and splits, selecting the partition that maximizes <b>Information Gain</b> (the reduction in weighted Gini impurity)."
    ))

    flowables.append(h1("2. Random Forest Architecture: Bagging & Feature Randomness"))
    flowables.append(p(
        "While individual decision trees are highly intuitive, they suffer from a fatal flaw: <b>high variance</b>. A single deep decision tree easily "
        "memorizes training noise and is hypersensitive to minute perturbations in the dataset. "
        "Random Forest overcomes this limitation through an ensemble technique called <b>Bootstrap Aggregating (Bagging)</b> paired with <b>Random Feature Subspace Selection</b>:"
    ))
    flowables.append(bullet("<b>1. Bootstrap Sampling:</b> Given a training dataset of $N$ rows, the algorithm generates $B$ independent bootstrap datasets by sampling $N$ instances <i>with replacement</i>. Statistically, each bootstrap sample contains roughly 63.2% unique rows, leaving ~36.8% unselected as 'Out-of-Bag' (OOB) samples."))
    flowables.append(bullet("<b>2. Feature Randomness:</b> When splitting a node within an ensemble tree, the algorithm considers only a random subset of features (typically $\\sqrt{M}$ where $M$ is total features) rather than all features. This decorrelates the individual trees, preventing dominant features from dictating every split."))
    flowables.append(bullet("<b>3. Majority Voting:</b> During inference, all 100 decision trees cast an independent vote. The ensemble output is determined by soft voting (averaging the predicted probabilities across all trees) and assigning the class with the highest average."))

    flowables.append(h1("3. Actual ML Training Code Walkthrough (`ml_model.py`)"))
    flowables.append(p(
        "Let us examine the exact implementation of model training in `MlService/ml_model.py`:"
    ))
    flowables.append(code_box(
        "def main():\n"
        "    original_count, exact_duplicates, df = load_clean_blackspots(SOURCE_CSV)\n"
        "    write_training_data(df)\n"
        "    \n"
        "    # 1. Fit LabelEncoders for all categorical features\n"
        "    le_weather, le_road, le_density, le_risk = (LabelEncoder() for _ in range(4))\n"
        "    df['weather_enc'] = le_weather.fit_transform(df['weather'])\n"
        "    df['road_enc']    = le_road.fit_transform(df['road_type'])\n"
        "    df['density_enc'] = le_density.fit_transform(df['traffic_density'])\n"
        "    df['risk_enc']    = le_risk.fit_transform(df['risk_level'])\n"
        "    \n"
        "    # 2. Derive domain-specific boolean features\n"
        "    df['is_night']       = ((df['time_of_day'] >= 20) | (df['time_of_day'] <= 5)).astype(int)\n"
        "    df['is_peak']        = (((df['time_of_day'] >= 8) & (df['time_of_day'] <= 10)) |\n"
        "                            ((df['time_of_day'] >= 17) & (df['time_of_day'] <= 20))).astype(int)\n"
        "    df['is_bad_weather'] = df['weather'].isin(['Rain', 'Fog', 'Haze']).astype(int)\n"
        "    \n"
        "    # 3. Stratified 75/25 Train-Test Split\n"
        "    X, y = df[FEATURES], df['risk_enc']\n"
        "    X_train, X_test, y_train, y_test = train_test_split(\n"
        "        X, y, test_size=0.25, random_state=42, stratify=y\n"
        "    )\n"
        "    \n"
        "    # 4. Instantiate & Train RandomForestClassifier\n"
        "    model = RandomForestClassifier(\n"
        "        n_estimators=100, max_depth=10, min_samples_split=5,\n"
        "        min_samples_leaf=2, class_weight='balanced', random_state=42, n_jobs=-1\n"
        "    )\n"
        "    model.fit(X_train, y_train)\n"
        "    \n"
        "    # 5. Serialize Model & Metadata\n"
        "    joblib.dump(model, os.path.join(BASE, 'model.pkl'))\n"
        "    # Dump LabelEncoders & model_metadata.json ...",
        language="python"
    ))

    flowables.append(h1("4. Dataset & Model Evaluation Analysis"))
    flowables.append(p(
        "The training script processes `MlService/nagpur_accident_dataset.csv`, which contains <b>20 canonical accident records</b> across Nagpur. "
        "The ordered 10-dimensional feature vector $\\mathbf{X}$ is composed strictly as follows:"
    ))
    flowables.append(bullet("`latitude` (float) — WGS84 geographic coordinate"))
    flowables.append(bullet("`longitude` (float) — WGS84 geographic coordinate"))
    flowables.append(bullet("`time_of_day` (int) — 24-hour integer hour [0–23]"))
    flowables.append(bullet("`weather_enc` (int) — Encoded: Clear=0, Cloudy=1, Fog=2, Haze=3, Rain=4"))
    flowables.append(bullet("`road_enc` (int) — Encoded: City Road=0, Flyover=1, Highway=2, Junction=3, Ring Road=4, Urban=5"))
    flowables.append(bullet("`density_enc` (int) — Encoded: High=0, Low=1, Medium=2"))
    flowables.append(bullet("`accident_count` (float) — Historical incident tally at the coordinate"))
    flowables.append(bullet("`is_night` (int) — Binary flag: 1 if night, 0 otherwise"))
    flowables.append(bullet("`is_peak` (int) — Binary flag: 1 if morning or evening rush hour, 0 otherwise"))
    flowables.append(bullet("`is_bad_weather` (int) — Binary flag: 1 if Rain, Fog, or Haze, 0 otherwise"))

    flowables.append(callout(
        "CRITICAL SCIENTIFIC EVALUATION FOR VIVA EXAMINERS",
        "In `model_metadata.json`, the recorded test accuracy is listed as <b>1.0 (100%)</b>. In a university examination or technical interview, "
        "an astute examiner will challenge this figure. You must respond transparently: <i>'The 100% test accuracy was achieved on a 5-record holdout split "
        "(25% of 20 total records). While this validates that the training pipeline and feature encoding function correctly without data leakage, "
        "it is strictly an exploratory result on a prototype dataset. We deliberately refrained from synthetically duplicating records, as doing so "
        "would induce severe data leakage. For production readiness, the model must be retrained on thousands of municipal police accident logs.'</i>",
        kind='warn'
    ))

    # Summary Section
    flowables.extend(chapter_summary_section(
        "Chapter 5 dissected the mathematical machinery of Decision Trees and Random Forests. We traced how Bootstrap Aggregation and feature subspace "
        "selection reduce ensemble variance, stepped through the actual Python implementation in `ml_model.py`, and critically appraised the 100% "
        "accuracy metric on the 20-row Nagpur blackspot dataset.",
        [
            ["Bootstrap Aggregation (Bagging)", "Ensemble method that trains multiple models in parallel on random subsamples drawn with replacement."],
            ["Gini Impurity", "A metric measuring the statistical probability of a randomly chosen element being misclassified in a subset."],
            ["Feature Subspace Randomness", "Restricting split evaluations to a random subset of features to decorrelate individual ensemble trees."],
            ["Soft Voting", "Ensemble decision rule that averages predicted class probabilities rather than counting discrete binary votes."],
            ["Data Leakage", "A critical error where information from the test dataset contaminates the training phase, artificially inflating accuracy."]
        ],
        [
            "Random Forests combine 100 decision trees to drastically reduce variance compared to a single decision tree.",
            "The model utilizes 10 ordered features including coordinates, temporal flags, encoded road classes, and weather states.",
            "`class_weight='balanced'` adjusts tree split penalties inversely proportional to class frequencies to handle imbalances.",
            "The 100% test accuracy is an exploratory holdout artifact on 5 test samples, not proof of real-world perfection."
        ],
        [
            "How does Random Forest prevent the overfitting characteristic of standard Decision Trees?",
            "Explain the mathematical difference between Gini Impurity and Entropy in decision tree split criteria.",
            "Why must categorical LabelEncoders be serialized alongside the model binary?",
            "What occurs during inference if an incoming request provides a categorical string not seen during training?",
            "Why does synthetic data duplication (data manufacturing) lead to misleading accuracy figures in machine learning?"
        ],
        [
            "What specific hyperparameters (`max_depth`, `min_samples_split`, `min_samples_leaf`) are configured in `ml_model.py`?",
            "What are the four encoded classes present in `le_risk.pkl`?",
            "Why is `n_jobs=-1` passed to `RandomForestClassifier` during training?",
            "Where does `ml_service.py` load `model.pkl` and its associated encoders during microservice startup?"
        ]
    ))
    flowables.append(PageBreak())

    return flowables
