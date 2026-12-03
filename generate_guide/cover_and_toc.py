"""
Cover Page and Table of Contents for SafeRoute AI Study Guide
"""

from reportlab.platypus import Paragraph, Spacer, PageBreak, Table, TableStyle, HRFlowable
from reportlab.lib import colors
from .styles import (
    STYLES, PRIMARY_NAVY, SECONDARY_BLUE, TEAL_ACCENT, LIGHT_BG,
    BORDER_COLOR, USABLE_WIDTH, h1, h2, p, bullet, create_table
)

def get_cover_flowables():
    flowables = []

    # Outer decorative header block
    header_table = Table([[
        Paragraph("<b>TECHNICAL DOCUMENTATION & UNIVERSITY EXAMINATION MANUAL</b>", STYLES['CoverSubtitle'])
    ]], colWidths=[USABLE_WIDTH])
    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR)
    ]))
    flowables.append(header_table)
    flowables.append(Spacer(1, 35))

    # Main Title
    flowables.append(Paragraph("SafeRoute AI", STYLES['CoverTitle']))
    flowables.append(Spacer(1, 8))
    flowables.append(Paragraph("AI-Powered Road Accident Risk Prediction and Safe Route Recommendation System", STYLES['CoverSubtitle']))
    flowables.append(HRFlowable(width="100%", thickness=3, color=PRIMARY_NAVY, spaceBefore=12, spaceAfter=18))

    # Extended Description
    flowables.append(Paragraph(
        "A comprehensive textbook-grade educational study guide, architectural specification, and viva defense handbook. "
        "Engineered for deep comprehension of multi-tier intelligent transportation systems, combining spatial graph theory, "
        "probabilistic machine learning, asynchronous microservice architectures, and modern web GIS.",
        STYLES['CoverDesc']
    ))
    flowables.append(Spacer(1, 24))

    # Technical Pillar Cards
    pillars = [
        [
            Paragraph("<b>Predictive Machine Learning</b><br/><font color='#64748B'>Random Forest 3-class classifier trained on canonical Nagpur accident blackspot historical records with multi-factor risk categorization.</font>", STYLES['TableCell']),
            Paragraph("<b>Safety-Weighted A* Routing</b><br/><font color='#64748B'>Multi-objective pathfinding with dynamic risk penalties balancing travel distance, road geometry, lighting, surface, and blackspot proximity.</font>", STYLES['TableCell'])
        ],
        [
            Paragraph("<b>Lazy Graph Tile Subsystem</b><br/><font color='#64748B'>16-tile spatial partitioning over Nagpur road bounding box with LRU caching, overcoming cloud memory limits during graph construction.</font>", STYLES['TableCell']),
            Paragraph("<b>Enterprise Microservices</b><br/><font color='#64748B'>Spring Boot 3.4.6 backend, Python 3.11 Flask ML service, PostgreSQL on Supabase, and React 18 Leaflet GIS interface.</font>", STYLES['TableCell'])
        ]
    ]
    pt = Table(pillars, colWidths=[USABLE_WIDTH/2 - 5, USABLE_WIDTH/2 - 5])
    pt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 1, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    flowables.append(pt)
    flowables.append(Spacer(1, 35))

    # Meta Block
    meta_data = [
        [Paragraph("<b>Target Audience:</b> University Examiners, Project Evaluators, Technical Interviewers, and Full-Stack Developers", STYLES['CoverMeta'])],
        [Paragraph("<b>Domain Scope:</b> Nagpur Metropolitan Road Network (OSMnx MultiDiGraph, Bounding Box: 21.06°N–21.23°N, 79.00°E–79.18°E)", STYLES['CoverMeta'])],
        [Paragraph("<b>Architecture:</b> React 18 SPA + Java 17 Spring Boot + Python 3.11 Flask + PostgreSQL + Docker Multi-Stage", STYLES['CoverMeta'])],
        [Paragraph("<b>Academic Level:</b> Comprehensive B.Tech / M.Tech Computer Science & Engineering Capstone Project", STYLES['CoverMeta'])],
    ]
    mt = Table(meta_data, colWidths=[USABLE_WIDTH])
    mt.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor('#E2E8F0')),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
    ]))
    flowables.append(mt)

    flowables.append(PageBreak())
    return flowables

def get_toc_flowables():
    flowables = []

    flowables.append(Paragraph("TABLE OF CONTENTS", STYLES['ChapterTitle']))
    flowables.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_NAVY, spaceBefore=4, spaceAfter=14))

    flowables.append(p(
        "This study guide is systematically partitioned into 22 detailed chapters and 8 practical appendices. "
        "Each chapter covers theoretical foundations, detailed source code line-by-line analyses, mathematical formulations, "
        "verified implementation facts, and concludes with a structured five-part learning assessment."
    ))
    flowables.append(Spacer(1, 8))

    toc_items = [
        ["Ch 1", "Project Introduction & Foundational Concepts", "Overview, Problem Statement, Objectives, Scope & Limitations"],
        ["Ch 2", "Complete System Architecture & Inter-Service Flows", "3-Tier Microservices, Request Flow Diagrams, Production Topology"],
        ["Ch 3", "Comprehensive Technology Stack Analysis", "Java 17, Spring Boot, Python, Flask, React, PostgreSQL, OSMnx, Docker"],
        ["Ch 4", "Machine Learning Fundamentals & Concepts", "Supervised Learning, Classification vs Regression, Preprocessing, Metrics"],
        ["Ch 5", "Random Forest Algorithm & Model Training Deep-Dive", "Ensemble Bagging, Decision Trees, Hyperparameters, Model Serialization"],
        ["Ch 6", "Accident Risk Prediction Engine", "Spatial, Temporal & Environmental Risk Scoring, /predict-risk Endpoint"],
        ["Ch 7", "Graph Theory & Classical Routing Algorithms", "Road Networks as Graphs, Dijkstra, A* Search, Admissible Heuristics"],
        ["Ch 8", "Safety-Weighted A* Algorithm & Dynamic Cost Model", "Cost Formulas, 500-pt Risk Penalty, Shortest vs Safest Route Tradeoff"],
        ["Ch 9", "Accident Blackspot Detection & Spatial Indexing", "KD-Tree Proximity Lookups, 250m Radius Decay, 20 Nagpur Blackspots"],
        ["Ch 10", "Weather & Time-Based Multi-Factor Analysis", "OpenWeatherMap, TomTom Flow, Congestion Formulas, Temporal Peak Windows"],
        ["Ch 11", "Python Flask ML Microservice & Lazy Tile Subsystem", "Flask API, /health, /safe-route, 16 Overlapping Tiles, Memory Optimization"],
        ["Ch 12", "Java & Spring Boot Backend Microservice", "Architecture, SecurityConfig, JWT Filter, Controllers, RestTemplate Bridges"],
        ["Ch 13", "React 18 Frontend Architecture & User Experience", "Component Hierarchy, AuthContext, Page Routing, MapPage, NavigatePage"],
        ["Ch 14", "Leaflet & Geospatial Map Integration", "React-Leaflet, 4 Tile Providers, Custom Pulsing Markers, Polylines"],
        ["Ch 15", "Database Schema, JPA Mappings & SQL Queries", "PostgreSQL Entities (User, Hazard, AccidentRecord), Relations, DDL"],
        ["Ch 16", "Complete Feature-Wise Working & End-to-End Execution", "13 Implemented Features: Auth, Routes, Fallbacks, Alerts, Admin Console"],
        ["Ch 17", "Complete REST API Reference & Payload Specifications", "Full Spring Boot & Flask API Documentation with JSON Examples"],
        ["Ch 18", "Software Testing, Verification & Test Suite Coverage", "JUnit 5, MockMvc, 25 Passing Pytest Suites, Integration Test Sanity"],
        ["Ch 19", "DevOps, Multi-Stage Docker & Cloud Deployment", "Render Docker Builds, Vercel Static Deployments, Supabase Pooler, CORS"],
        ["Ch 20", "Troubleshooting Guide & Verified Historical Challenges", "11 Real-World Bugs: OOM, 504 Timeouts, Stale Manifests, CORS Preflight"],
        ["Ch 21", "Comprehensive Viva & Technical Interview Preparation", "118 Questions Across 17 Categories, 1/3/5-Min Pitches, Examiner Traps"],
        ["Ch 22", "Source Code Directory Guide & Prioritized Study Plan", "Complete Repository Directory Tree, File Responsibilities, Reading Order"],
        ["App A", "Complete Technical Glossary", "Alphabetical Definitions of 45+ Core Engineering Terms"],
        ["App B", "Master Mathematical & Algorithmic Formulas Reference", "Haversine, A* Weight, Dynamic Risk, Gini Impurity, Confusion Matrix"],
        ["App C", "Master Algorithm Specifications & Pseudocode", "Safety-Weighted A*, KD-Tree Radius Query, Route Polyline Projection"],
        ["App D", "Quick API Endpoint & Access Control Matrix", "Summary Matrix of All Endpoints, Methods, Roles, and Timeouts"],
        ["App E", "Top 15 Most Critical Source Code Files", "Prioritized Source Files for Architectural Review"],
        ["App F", "Final 1-Day Viva Revision Cheat Sheet", "High-Yield Summary for Quick Pre-Exam Recall"],
        ["App G", "15-Day Structured Project Mastery Study Plan", "Day-by-Day Roadmap to Master the Entire Codebase"],
        ["App H", "Project Self-Assessment & Competency Checklist", "40-Point Readiness Verification for Defense"]
    ]

    t_data = []
    for item in toc_items:
        t_data.append([
            Paragraph(f"<b>{item[0]}</b>", STYLES['TableCellBold']),
            Paragraph(f"<b>{item[1]}</b>", STYLES['TableCellBold']),
            Paragraph(f"<font color='#64748B'>{item[2]}</font>", STYLES['TableCell'])
        ])

    table = Table(t_data, colWidths=[40, 200, USABLE_WIDTH - 240])
    table.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 3),
        ('RIGHTPADDING', (0,0), (-1,-1), 3),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    flowables.append(table)

    flowables.append(PageBreak())
    return flowables
