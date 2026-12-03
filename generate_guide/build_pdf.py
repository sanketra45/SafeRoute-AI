"""
SafeRoute AI Complete Study Guide - Master PDF Builder
======================================================
Compiles all 22 chapters and 8 appendices into the final PDF:
SafeRoute_AI_Complete_Project_Study_Guide.pdf
"""

import os
import sys
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate

from generate_guide.styles import (
    NumberedCanvas, MARGIN, PAGE_WIDTH, PAGE_HEIGHT
)
from generate_guide.cover_and_toc import get_cover_flowables, get_toc_flowables
from generate_guide.chapters_1_5 import get_chapters_1_5
from generate_guide.chapters_6_10 import get_chapters_6_10
from generate_guide.chapters_11_15 import get_chapters_11_15
from generate_guide.chapters_16_20 import get_chapters_16_20
from generate_guide.chapters_21_22 import get_chapters_21_22
from generate_guide.appendices import get_appendices

OUTPUT_PDF = os.path.join(BASE_DIR, "SafeRoute_AI_Complete_Project_Study_Guide.pdf")

def build_complete_guide():
    start_time = time.time()
    print("=" * 70)
    print(" SafeRoute AI — Complete Project Study Guide PDF Generator")
    print("=" * 70)
    print(f"Target Output: {OUTPUT_PDF}")

    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=MARGIN,
        bottomMargin=MARGIN
    )

    story = []

    print("[1/8] Compiling Cover Page...")
    story.extend(get_cover_flowables())

    print("[2/8] Compiling Table of Contents...")
    story.extend(get_toc_flowables())

    print("[3/8] Compiling Chapters 1 to 5 (Intro, Architecture, Tech Stack, ML Basics, Random Forest)...")
    story.extend(get_chapters_1_5())

    print("[4/8] Compiling Chapters 6 to 10 (Prediction, Graph Theory, Safety A*, Blackspots, Weather)...")
    story.extend(get_chapters_6_10())

    print("[5/8] Compiling Chapters 11 to 15 (Flask Service, Spring Boot, React UI, Leaflet, Database)...")
    story.extend(get_chapters_11_15())

    print("[6/8] Compiling Chapters 16 to 20 (Features, APIs, Testing, DevOps, Troubleshooting)...")
    story.extend(get_chapters_16_20())

    print("[7/8] Compiling Chapters 21 & 22 (124 Viva Questions & Source Code Directory Guide)...")
    story.extend(get_chapters_21_22())

    print("[8/8] Compiling Appendices A to H (Glossary, Formulas, Algorithms, API Matrix, Cheat Sheet, Plan)...")
    story.extend(get_appendices())

    print(f"Total Flowables in Document Story: {len(story)}")
    print("Building PDF with ReportLab NumberedCanvas (Two-Pass Page Compilation)...")

    doc.build(story, canvasmaker=NumberedCanvas)

    elapsed = time.time() - start_time
    file_size_mb = os.path.getsize(OUTPUT_PDF) / (1024 * 1024)

    print("=" * 70)
    print(f"[SUCCESS] PDF Generated Successfully in {elapsed:.2f} seconds!")
    print(f"Output File: {OUTPUT_PDF}")
    print(f"File Size  : {file_size_mb:.2f} MB")
    print("=" * 70)

if __name__ == "__main__":
    build_complete_guide()
