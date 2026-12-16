import json
import os
import re
import time
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

import streamlit as st
from groq import APIConnectionError, APIError, AuthenticationError, Groq, RateLimitError

# ==============================================================================
# 1. PAGE CONFIGURATION & ULTRA-POLISHED AI SAAS GLASSMORPHIC DESIGN SYSTEM
# ==============================================================================
st.set_page_config(
    page_title="SocioGen Guard & Co-Pilot | Socio-Technical AI Workbench",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

:root {
    --surface-void: #040710;
    --surface-abyss: #080e1c;
    --surface-glass: rgba(15, 23, 42, 0.72);
    --surface-glass-elevated: rgba(24, 36, 65, 0.88);
    --hairline-border: rgba(148, 163, 184, 0.15);
    --hairline-accent: rgba(129, 140, 248, 0.42);
    --text-ink: #f8fafc;
    --text-slate: #94a3b8;
    --text-dim: #64748b;
}

/* Global Typography */
html, body, [class*="css"], .stMarkdown, .stText, p, span, label, div {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

code, pre, .stCode, [class*="font-mono"] {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Ambient Multi-Aurora Canvas */
.stApp {
    background:
        radial-gradient(ellipse 80% 48% at 12% 2%, rgba(99, 102, 241, 0.20), transparent 62%),
        radial-gradient(ellipse 70% 45% at 88% 6%, rgba(34, 211, 238, 0.16), transparent 60%),
        radial-gradient(ellipse 65% 45% at 52% 98%, rgba(16, 185, 129, 0.10), transparent 65%),
        linear-gradient(180deg, #040710 0%, #080e1c 50%, #040710 100%);
    color: var(--text-ink);
    overflow-x: hidden;
}

.main .block-container {
    max-width: 1400px;
    padding-top: 1.3rem;
    padding-bottom: 3rem;
}

/* Top Chrome Polish */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {
    background: rgba(4, 7, 16, 0.72);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-bottom: 1px solid rgba(148, 163, 184, 0.08);
}

/* Sidebar Control Plane */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(10, 15, 30, 0.97) 0%, rgba(5, 9, 19, 0.99) 100%);
    border-right: 1px solid var(--hairline-border);
    box-shadow: 14px 0 40px rgba(0, 0, 0, 0.5);
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.3rem;
    padding-bottom: 2rem;
}

section[data-testid="stSidebar"] hr {
    border-color: rgba(148, 163, 184, 0.12);
    margin: 0.95rem 0;
}

.sidebar-brand {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 90% 15%, rgba(34, 211, 238, 0.18), transparent 55%),
        linear-gradient(135deg, rgba(99, 102, 241, 0.20), rgba(15, 23, 42, 0.85));
    border: 1px solid rgba(129, 140, 248, 0.35);
    border-radius: 18px;
    padding: 1.05rem 1.1rem;
    margin-bottom: 1rem;
    box-shadow: 0 10px 26px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.1);
}

.sidebar-brand-title {
    font-size: 1.12rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #ffffff;
    margin: 0 0 0.25rem 0;
}

.sidebar-brand-sub {
    font-size: 0.76rem;
    color: var(--text-slate);
    line-height: 1.42;
    margin: 0;
}

.sidebar-section-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.69rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: #818cf8;
    margin: 0.2rem 0 0.55rem 0;
}

/* Hero Banner with Shimmer Sweep */
.hero-banner {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 90% 18%, rgba(34, 211, 238, 0.18), transparent 44%),
        radial-gradient(circle at 14% 86%, rgba(99, 102, 241, 0.22), transparent 48%),
        linear-gradient(135deg, rgba(17, 26, 51, 0.94) 0%, rgba(11, 18, 36, 0.90) 52%, rgba(14, 31, 53, 0.94) 100%);
    border: 1px solid rgba(129, 140, 248, 0.36);
    border-radius: 26px;
    padding: 2.05rem 2.3rem;
    margin-bottom: 1.45rem;
    box-shadow:
        0 26px 65px rgba(0, 0, 0, 0.55),
        0 0 40px rgba(99, 102, 241, 0.12),
        inset 0 1px 0 rgba(255, 255, 255, 0.14);
    animation: heroEntrance 0.62s cubic-bezier(0.16, 1, 0.3, 1) both;
}

.hero-banner::after {
    content: "";
    position: absolute;
    top: 0;
    left: -120%;
    width: 65%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.045), transparent);
    transform: skewX(-18deg);
    animation: shimmerSweep 7s infinite ease-in-out;
    pointer-events: none;
}

.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.71rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #67e8f9;
    background: rgba(8, 145, 178, 0.18);
    border: 1px solid rgba(103, 232, 249, 0.32);
    padding: 0.34rem 0.82rem;
    border-radius: 999px;
    margin-bottom: 0.85rem;
    box-shadow: 0 4px 16px rgba(6, 182, 212, 0.15);
}

.hero-title {
    font-size: clamp(1.85rem, 3.1vw, 2.55rem);
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.12;
    margin: 0 0 0.6rem 0;
    background: linear-gradient(100deg, #ffffff 0%, #e2e8f0 48%, #67e8f9 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    color: #94a3b8;
    font-size: 0.99rem;
    line-height: 1.62;
    max-width: 920px;
    margin: 0 0 1.25rem 0;
}

.badge-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    align-items: center;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
    font-size: 0.78rem;
    font-weight: 600;
    padding: 0.38rem 0.9rem;
    border-radius: 999px;
    border: 1px solid var(--hairline-border);
    background: rgba(9, 15, 30, 0.8);
    backdrop-filter: blur(10px);
    color: #e2e8f0;
    transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.22s ease, box-shadow 0.22s ease;
}

.status-pill:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 22px rgba(0, 0, 0, 0.35);
}

.pill-indigo {
    border-color: rgba(129, 140, 248, 0.45);
    color: #c7d2fe;
    background: rgba(79, 70, 229, 0.18);
}

.pill-cyan {
    border-color: rgba(34, 211, 238, 0.45);
    color: #a5f3fc;
    background: rgba(8, 145, 178, 0.18);
}

.pill-emerald {
    border-color: rgba(52, 211, 153, 0.45);
    color: #a7f3d0;
    background: rgba(5, 150, 105, 0.18);
}

/* Composer Stage */
.composer-header-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.55rem;
}

.composer-title {
    font-size: 1.0rem;
    font-weight: 700;
    color: #f1f5f9;
    letter-spacing: -0.01em;
    margin: 0;
}

.lens-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.74rem;
    color: #cbd5e1;
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(129, 140, 248, 0.25);
    padding: 0.28rem 0.78rem;
    border-radius: 999px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
}

.stTextArea textarea {
    background: rgba(10, 16, 31, 0.82) !important;
    backdrop-filter: blur(14px) !important;
    border: 1px solid rgba(148, 163, 184, 0.22) !important;
    border-radius: 18px !important;
    color: #f8fafc !important;
    font-size: 0.95rem !important;
    line-height: 1.62 !important;
    padding: 1rem 1.15rem !important;
    box-shadow: inset 0 2px 12px rgba(0, 0, 0, 0.38) !important;
    transition: border-color 0.22s ease, box-shadow 0.22s ease, background 0.22s ease !important;
}

.stTextArea textarea:focus {
    background: rgba(15, 23, 42, 0.94) !important;
    border-color: rgba(129, 140, 248, 0.72) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.20), inset 0 2px 12px rgba(0, 0, 0, 0.38) !important;
}

/* Interactive Buttons */
.stButton > button {
    border-radius: 13px !important;
    font-weight: 600 !important;
    transition: all 0.22s cubic-bezier(0.22, 1, 0.36, 1) !important;
}

.stButton > button:not([kind="primary"]) {
    background: rgba(15, 23, 42, 0.78) !important;
    color: #e2e8f0 !important;
    border: 1px solid rgba(148, 163, 184, 0.24) !important;
    backdrop-filter: blur(10px);
}

.stButton > button:not([kind="primary"]):hover {
    background: rgba(30, 41, 59, 0.94) !important;
    border-color: rgba(129, 140, 248, 0.48) !important;
    transform: translateY(-1.5px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.35);
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #4f46e5 0%, #6366f1 48%, #0891b2 100%) !important;
    color: #ffffff !important;
    border: 1px solid rgba(165, 180, 252, 0.5) !important;
    padding: 0.72rem 1.4rem !important;
    box-shadow: 0 12px 30px rgba(79, 70, 229, 0.40), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
}

.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) scale(1.008);
    box-shadow: 0 16px 36px rgba(6, 182, 212, 0.36), 0 12px 30px rgba(79, 70, 229, 0.45) !important;
    border-color: #67e8f9 !important;
}

.stButton > button[kind="primary"]:active {
    transform: translateY(0px) scale(0.992);
}

/* Telemetry Strip */
.telemetry-bar {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.65rem;
    background: rgba(12, 19, 37, 0.78);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(129, 140, 248, 0.22);
    border-radius: 15px;
    padding: 0.68rem 1.05rem;
    margin-bottom: 1.05rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.77rem;
    color: #94a3b8;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.28);
    animation: cardFadeUp 0.4s ease-out both;
}

.telemetry-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #10b981;
    box-shadow: 0 0 12px #10b981;
    margin-right: 0.45rem;
    animation: pulseGlow 2.2s infinite ease-in-out;
}

/* 4-Card Executive KPI Strip */
.kpi-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(160deg, rgba(20, 31, 56, 0.82) 0%, rgba(11, 18, 34, 0.76) 100%);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid var(--hairline-border);
    border-top: 2px solid rgba(129, 140, 248, 0.45);
    border-radius: 20px;
    padding: 1.3rem 1.4rem;
    height: 100%;
    transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.26s ease, box-shadow 0.26s ease;
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.36), inset 0 1px 0 rgba(255, 255, 255, 0.07);
    animation: cardFadeUp 0.48s cubic-bezier(0.16, 1, 0.3, 1) both;
}

.kpi-card:hover {
    transform: translateY(-4px);
    border-color: var(--hairline-accent);
    box-shadow: 0 20px 42px rgba(0, 0, 0, 0.46), 0 0 32px rgba(99, 102, 241, 0.18);
}

.kpi-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.69rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-slate);
    margin-bottom: 0.5rem;
}

.kpi-value {
    font-size: 1.44rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: var(--text-ink);
    line-height: 1.22;
    margin-bottom: 0.4rem;
}

.kpi-meta {
    font-size: 0.82rem;
    color: var(--text-slate);
    line-height: 1.42;
}

/* Three-Tier Taxonomy Cards */
.taxonomy-box {
    background: linear-gradient(155deg, rgba(16, 25, 46, 0.86), rgba(9, 15, 29, 0.80));
    backdrop-filter: blur(14px);
    border: 1px solid rgba(129, 140, 248, 0.24);
    border-radius: 18px;
    padding: 1.1rem 1.25rem;
    height: 100%;
    margin-bottom: 0.75rem;
    transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease;
    animation: cardFadeUp 0.52s ease-out both;
}

.taxonomy-box:hover {
    transform: translateY(-3px);
    border-color: rgba(103, 232, 249, 0.48);
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.34);
}

.taxonomy-tier-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 700;
    color: #818cf8;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 0.38rem;
}

.taxonomy-tier-body {
    font-size: 0.86rem;
    color: #cbd5e1;
    line-height: 1.54;
}

/* Glassmorphic Editorial Cards */
.glass-card {
    background: linear-gradient(160deg, rgba(18, 27, 50, 0.80) 0%, rgba(10, 16, 31, 0.74) 100%);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid var(--hairline-border);
    border-radius: 20px;
    padding: 1.4rem 1.5rem;
    margin-bottom: 1.1rem;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.24s ease, box-shadow 0.24s ease;
    animation: cardFadeUp 0.45s ease-out both;
}

.glass-card:hover {
    transform: translateY(-2.5px);
    border-color: rgba(129, 140, 248, 0.34);
    box-shadow: 0 18px 42px rgba(0, 0, 0, 0.42);
}

.card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem;
    margin-bottom: 0.85rem;
    padding-bottom: 0.68rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.12);
}

.card-title {
    font-size: 1.04rem;
    font-weight: 700;
    letter-spacing: -0.015em;
    color: #f8fafc;
    margin: 0;
}

/* Semantic Risk Badges */
.risk-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.71rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 0.28rem 0.76rem;
    border-radius: 999px;
    white-space: nowrap;
}

.risk-low {
    background: rgba(16, 185, 129, 0.16);
    color: #6ee7b7;
    border: 1px solid rgba(16, 185, 129, 0.40);
    box-shadow: 0 0 16px rgba(16, 185, 129, 0.14);
}

.risk-verify {
    background: rgba(245, 158, 11, 0.17);
    color: #fcd34d;
    border: 1px solid rgba(245, 158, 11, 0.44);
    box-shadow: 0 0 16px rgba(245, 158, 11, 0.14);
}

.risk-high {
    background: rgba(244, 63, 94, 0.17);
    color: #fda4af;
    border: 1px solid rgba(244, 63, 94, 0.44);
    box-shadow: 0 0 16px rgba(244, 63, 94, 0.16);
}

/* Audit & Workflow List Items */
.audit-item {
    background: rgba(13, 21, 40, 0.72);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(148, 163, 184, 0.11);
    border-left: 3.5px solid #6366f1;
    border-radius: 13px;
    padding: 0.8rem 1.05rem;
    margin-bottom: 0.62rem;
    font-size: 0.9rem;
    line-height: 1.54;
    color: #e2e8f0;
    transition: transform 0.18s ease, background 0.18s ease, border-color 0.18s ease;
}

.audit-item:hover {
    transform: translateX(4px);
    background: rgba(22, 33, 62, 0.88);
    border-color: rgba(148, 163, 184, 0.24);
}

.audit-item.amber { border-left-color: #f59e0b; }
.audit-item.rose { border-left-color: #f43f5e; }
.audit-item.emerald { border-left-color: #10b981; }
.audit-item.cyan { border-left-color: #22d3ee; }

/* Navigation Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.48rem;
    background: rgba(11, 17, 32, 0.85);
    backdrop-filter: blur(14px);
    padding: 0.48rem;
    border-radius: 17px;
    border: 1px solid var(--hairline-border);
    margin-bottom: 1.05rem;
    flex-wrap: wrap;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 12px;
    padding: 0.62rem 1.08rem;
    font-weight: 600;
    font-size: 0.88rem;
    color: #94a3b8;
    border: 1px solid transparent;
    transition: all 0.2s ease;
}

.stTabs [data-baseweb="tab"]:hover {
    color: #e2e8f0;
    background: rgba(30, 41, 59, 0.6);
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.30), rgba(8, 145, 178, 0.24)) !important;
    color: #ffffff !important;
    border: 1px solid rgba(129, 140, 248, 0.50) !important;
    box-shadow: 0 8px 20px rgba(79, 70, 229, 0.25);
}

/* Code & Dataframe Polish */
.stCode {
    border-radius: 15px !important;
    border: 1px solid rgba(148, 163, 184, 0.16) !important;
    box-shadow: inset 0 2px 12px rgba(0, 0, 0, 0.38);
}

[data-testid="stDataFrame"] {
    border-radius: 15px;
    overflow: hidden;
    border: 1px solid rgba(148, 163, 184, 0.16);
}

/* Checkboxes */
.stCheckbox label {
    background: rgba(13, 21, 40, 0.62);
    border: 1px solid rgba(148, 163, 184, 0.12);
    border-radius: 12px;
    padding: 0.58rem 0.9rem;
    width: 100%;
    transition: background 0.18s ease, border-color 0.18s ease;
}

.stCheckbox label:hover {
    background: rgba(22, 33, 62, 0.84);
    border-color: rgba(129, 140, 248, 0.38);
}

/* Keyframe Animations */
@keyframes heroEntrance {
    from { opacity: 0; transform: translateY(-12px) scale(0.992); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}

@keyframes cardFadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulseGlow {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.55; transform: scale(1.25); }
}

@keyframes shimmerSweep {
    0%, 70% { left: -120%; }
    100% { left: 160%; }
}

/* Responsive Adjustments */
@media (max-width: 768px) {
    .hero-banner {
        padding: 1.35rem 1.25rem;
        border-radius: 20px;
    }
    .kpi-card, .glass-card, .taxonomy-box {
        padding: 1.05rem 1.1rem;
        border-radius: 16px;
    }
    .kpi-value {
        font-size: 1.24rem;
    }
}

/* ------------------------------------------------------------------
   PREMIUM UI REFINEMENT LAYER
   Visual-only overrides. No Streamlit state, business logic, or APIs.
------------------------------------------------------------------- */

/* Cleaner page rhythm and readable content width */
.main .block-container {
    max-width: 1460px;
    padding-left: clamp(1rem, 3vw, 2.4rem);
    padding-right: clamp(1rem, 3vw, 2.4rem);
}

/* Refined headings and body copy */
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
.stMarkdown h4, .stMarkdown h5 {
    letter-spacing: -0.035em;
}
.stMarkdown h3 {
    margin-top: 1.35rem;
    margin-bottom: 0.85rem;
    color: #f1f5f9;
}
.stMarkdown h5 {
    color: #dbeafe;
    font-weight: 700;
}

/* Streamlit inputs: unified premium control surfaces */
.stTextInput input,
.stTextArea textarea,
.stSelectbox [data-baseweb="select"] > div,
.stMultiSelect [data-baseweb="select"] > div,
.stNumberInput input {
    background: rgba(9, 16, 32, 0.88) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(148, 163, 184, 0.20) !important;
    border-radius: 14px !important;
    transition: border-color .2s ease, box-shadow .2s ease, background .2s ease !important;
}
.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border-color: rgba(129, 140, 248, .78) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, .17) !important;
}
[data-baseweb="popover"] {
    border: 1px solid rgba(129, 140, 248, .28) !important;
    border-radius: 14px !important;
    overflow: hidden;
    box-shadow: 0 18px 48px rgba(0, 0, 0, .42) !important;
}
[data-baseweb="menu"] {
    background: #101a30 !important;
}
[data-baseweb="menu"] li:hover {
    background: rgba(99, 102, 241, .18) !important;
}

/* Buttons: consistent sizing, depth, and keyboard accessibility */
.stButton > button,
.stDownloadButton > button {
    min-height: 2.75rem;
    border-radius: 13px !important;
    font-weight: 700 !important;
    letter-spacing: -.01em;
}
.stButton > button:focus-visible,
.stDownloadButton > button:focus-visible,
.stTabs button:focus-visible {
    outline: 2px solid #67e8f9 !important;
    outline-offset: 3px !important;
}
.stDownloadButton > button {
    background: linear-gradient(135deg, #4338ca, #6366f1 58%, #0891b2) !important;
    color: #fff !important;
    border: 1px solid rgba(165, 180, 252, .48) !important;
    box-shadow: 0 10px 26px rgba(79, 70, 229, .28) !important;
    transition: transform .2s ease, box-shadow .2s ease !important;
}
.stDownloadButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 15px 32px rgba(79, 70, 229, .38) !important;
}

/* Cards and dashboard surfaces */
.glass-card, .kpi-card, .taxonomy-box {
    isolation: isolate;
}
.glass-card {
    background:
        radial-gradient(circle at 100% 0%, rgba(99, 102, 241, .075), transparent 38%),
        linear-gradient(155deg, rgba(20, 30, 54, .88), rgba(8, 14, 28, .84));
}
.kpi-card::before {
    content: "";
    position: absolute;
    inset: 0 0 auto 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(165, 180, 252, .72), transparent);
    pointer-events: none;
}
.card-title {
    line-height: 1.4;
}
.audit-item {
    overflow-wrap: anywhere;
}

/* More legible tabs on narrow screens */
.stTabs [data-baseweb="tab-list"] {
    scrollbar-width: thin;
    scrollbar-color: rgba(129, 140, 248, .5) transparent;
}
.stTabs [data-baseweb="tab"] {
    white-space: normal;
    line-height: 1.35;
}

/* Sidebar controls */
section[data-testid="stSidebar"] .stSelectbox,
section[data-testid="stSidebar"] .stRadio,
section[data-testid="stSidebar"] .stSlider {
    margin-bottom: .65rem;
}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #9aaac1;
    line-height: 1.55;
}

/* Status and data surfaces */
[data-testid="stAlert"] {
    border-radius: 15px !important;
    border: 1px solid rgba(148, 163, 184, .18) !important;
}
[data-testid="stDataFrame"] {
    background: rgba(10, 16, 31, .72);
    box-shadow: 0 12px 30px rgba(0, 0, 0, .22);
}
hr {
    border-color: rgba(148, 163, 184, .13) !important;
}

/* Subtle scrollbar styling */
::-webkit-scrollbar {
    width: 9px;
    height: 9px;
}
::-webkit-scrollbar-track {
    background: rgba(4, 7, 16, .65);
}
::-webkit-scrollbar-thumb {
    background: rgba(100, 116, 139, .52);
    border: 2px solid rgba(4, 7, 16, .65);
    border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover {
    background: rgba(129, 140, 248, .72);
}

/* Mobile layout polish */
@media (max-width: 900px) {
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
    }
    .hero-title {
        font-size: clamp(1.7rem, 7vw, 2.25rem);
    }
    .hero-subtitle {
        font-size: .92rem;
    }
    .telemetry-bar {
        align-items: flex-start;
        flex-direction: column;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: .3rem;
        padding: .35rem;
    }
    .stTabs [data-baseweb="tab"] {
        padding: .55rem .7rem;
        font-size: .79rem;
    }
}
@media (max-width: 560px) {
    .hero-banner {
        padding: 1.2rem 1rem;
    }
    .badge-row {
        gap: .45rem;
    }
    .status-pill {
        font-size: .7rem;
        padding: .32rem .65rem;
    }
    .composer-header-row {
        align-items: flex-start;
        flex-direction: column;
    }
    .lens-chip {
        max-width: 100%;
        white-space: normal;
    }
    .stButton > button,
    .stDownloadButton > button {
        width: 100%;
        min-height: 2.65rem;
    }
}

/* Respect reduced-motion accessibility preferences */
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        scroll-behavior: auto !important;
        transition-duration: .01ms !important;
    }
}

</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ==============================================================================
# 2. DOMAIN KNOWLEDGE, TAXONOMY & HACKATHON PRESET REGISTRY
# ==============================================================================
IS_DEPARTMENTS: Dict[str, Dict[str, str]] = {
    "1. Business Process Management (BPM)": {
        "focus": "Automated process discovery, bottleneck diagnosis, intelligent process guidance, and next-gen RPA workflow blueprints.",
        "modeling_lens": "BPMN 2.0 swimlanes, gateway conditions, exception paths, and human-in-the-loop escalation triggers.",
        "socio_technical_priority": "Preventing opaque automation drift and preserving process accountability.",
    },
    "2. Decision Analytics & Data Science": {
        "focus": "Privacy-conscious workflow design, hallucination mitigation protocols, and translating complex XAI outputs (SHAP/LIME) into plain executive language.",
        "modeling_lens": "Decision tables, confidence calibration thresholds, and data-lineage verification pipelines.",
        "socio_technical_priority": "Surfacing probabilistic uncertainty (P(Y|X) vs. P(X,Y)) so decision-makers avoid automation bias.",
    },
    "3. Digital Business Management & Leadership": {
        "focus": "Defining human-AI role splits, smart workplace assistant guidelines, and upskilling profiles (e.g., prompt & governance leads).",
        "modeling_lens": "RACI-AI responsibility matrices, organizational change workflows, and capability maturity gates.",
        "socio_technical_priority": "Fostering co-creation over blind delegation and preventing unauthorized Shadow IT.",
    },
    "4. Economics of Information Systems": {
        "focus": "Estimating productivity gains vs. human verification overhead, open-source vs. proprietary model trade-offs, and IP value protection.",
        "modeling_lens": "Cost-benefit verification trees, token-compute efficiency tiers, and licensing boundary diagrams.",
        "socio_technical_priority": "Balancing inference frugality (Green AI) against epistemic verification labor.",
    },
    "5. Enterprise Modeling & Engineering": {
        "focus": "Generating structured textual specifications for ER, BPMN, and UML diagrams, plus API and Shadow IT governance policies.",
        "modeling_lens": "UML Sequence/Activity specs, Entity-Relationship schemas, and Zero-Trust API gateway boundaries.",
        "socio_technical_priority": "Enforcing structural traceability across Model, System, and Application layers.",
    },
    "6. Human-Computer Interaction (HCI) & Social Computing": {
        "focus": "Designing calibrated-trust indicators, accessible plain-language summaries, and education/assessment integrity checks.",
        "modeling_lens": "User-AI interaction loops, Theory of the Artificial Mind affordances, and friction-calibrated confirmation UIs.",
        "socio_technical_priority": "Calibrating trust so users neither reject valid AI support nor rubber-stamp fabricated outputs.",
    },
    "7. Information Systems Engineering & Technology": {
        "focus": "Embedding Design Science Research (DSR) principles, sustainability metrics, and computational creativity into structured Design Thinking sprints.",
        "modeling_lens": "DSR artifact evaluation matrices, carbon/token telemetry specs, and modular RAG-grounded pipelines.",
        "socio_technical_priority": "Translating theoretical foundation-model capabilities into auditable, sustainable IT artifacts.",
    },
}

DEMO_PRESETS: Dict[str, Dict[str, Any]] = {
    "Custom Scenario (Write Your Own)": {
        "department": "1. Business Process Management (BPM)",
        "strictness": "Strict Enterprise Compliance",
        "temperature": 0.25,
        "prompt": "",
        "tagline": "Define any workflow, draft, or business problem for socio-technical co-creation and audit.",
    },
    "Healthcare Triage Co-Pilot": {
        "department": "2. Decision Analytics & Data Science",
        "strictness": "Strict Enterprise Compliance",
        "temperature": 0.15,
        "tagline": "High-stakes clinical intake triage: hallucination traps, demographic bias & mandatory physician gates.",
        "prompt": (
            "We are designing an AI-assisted Emergency Department Intake & Triage Co-Pilot for a multi-hospital network. "
            "The system ingests patient symptom narratives, triage nurse notes, vital signs, and historical EHR summaries to draft "
            "preliminary acuity scores (ESI levels 1-5), suggest differential diagnostic questions, and generate handoff summaries. "
            "Clinicians have noted occasional fabricated medication dosages in draft summaries and subtle urgency disparities across "
            "non-native English speakers. Design a verifiable human-AI co-creation workflow, audit hallucination and bias vectors, "
            "and establish strict governance guardrails before pilot deployment."
        ),
    },
    "Enterprise BPM & RPA Modernization": {
        "department": "1. Business Process Management (BPM)",
        "strictness": "Strict Enterprise Compliance",
        "temperature": 0.25,
        "tagline": "Procure-to-Pay process discovery, BPMN/UML blueprint generation & Shadow IT containment.",
        "prompt": (
            "Our global manufacturing enterprise wants to modernize its legacy Procure-to-Pay (P2P) and supplier onboarding workflow "
            "using Generative AI agents integrated with existing RPA bots. Currently, analysts manually reconcile PDF invoices, "
            "draft vendor risk assessments, and paste sensitive supplier contracts into public consumer LLM chat tools (Shadow IT). "
            "Create a BPM & RPA co-creation blueprint with BPMN/UML specs, audit knowledge cut-off and IP leakage risks, and define "
            "an enterprise Shadow IT & API governance framework."
        ),
    },
    "Financial Credit & XAI Explainer": {
        "department": "6. Human-Computer Interaction (HCI) & Social Computing",
        "strictness": "Strict Enterprise Compliance",
        "temperature": 0.2,
        "tagline": "Translating SHAP/LIME credit risk signals into fair, plain-language customer explanations.",
        "prompt": (
            "A retail bank uses a gradient-boosted credit underwriting model (P(Y|X)) paired with SHAP feature attributions to "
            "evaluate small-business loan applications. We want to deploy a Generative AI Co-Pilot (P(X,Y)) that translates raw SHAP "
            "scores into personalized, empathetic, plain-language adverse-action notices and actionable credit-improvement steps for "
            "applicants, while assisting loan officers during borderline reviews. Audit the risk of the LLM inventing ungrounded "
            "approval promises, proxy demographic bias, and regulatory non-compliance, and design calibrated-trust UX safeguards."
        ),
    },
    "EdTech & Academic Assessment Assistant": {
        "department": "3. Digital Business Management & Leadership",
        "strictness": "Standard Balanced",
        "temperature": 0.35,
        "tagline": "Calibrated trust, IP originality & learning integrity in university capstone evaluation.",
        "prompt": (
            "A university Information Systems department is introducing an AI Co-Pilot to help students brainstorm system architectures, "
            "generate initial UML/ER diagrams, and receive formative rubric feedback on capstone proposals, while helping faculty spot "
            "logical gaps. However, faculty are concerned about students blindly copying AI-generated code/diagrams without comprehension, "
            "unclear copyright ownership of synthetic assets, and high compute costs during peak submission weeks. Build a socio-technical "
            "co-creation workflow, originality/IP guardrail plan, and accessible student-faculty governance charter."
        ),
    },
}

GROQ_MODELS: Dict[str, Dict[str, str]] = {
    "openai/gpt-oss-120b": {
        "label": "GPT-OSS 120B (Deep Reasoning)",
        "sustainability_tag": "Balanced Compute · High Epistemic Depth",
        "eco_note": "Recommended for complex BPMN/UML modeling, multi-pillar governance audits, and nuanced XAI synthesis.",
    },
    "openai/gpt-oss-20b": {
        "label": "GPT-OSS 20B (Eco / Frugal Mode)",
        "sustainability_tag": "Green AI · Ultra-Low Compute Footprint",
        "eco_note": "Operationalizes Feuerriegel et al.'s Green AI guidance with high throughput and low compute overhead.",
    },
}


# ==============================================================================
# 3. STRUCTURED PROMPT ENGINE & JSON / MARKDOWN ORCHESTRATOR
# ==============================================================================
def build_system_prompt(department: str, strictness: str, model_id: str) -> str:
    dept_info = IS_DEPARTMENTS.get(department, IS_DEPARTMENTS["1. Business Process Management (BPM)"])
    strictness_instruction = (
        "Apply MAXIMUM ENTERPRISE COMPLIANCE SCRUTINY: treat any unverified claim, missing data boundary, or external API call "
        "as a high-governance risk requiring explicit human sign-off and deterministic controls."
        if strictness == "Strict Enterprise Compliance"
        else "Apply BALANCED SOCIO-TECHNICAL SCRUTINY: distinguish practical low-risk automation from high-impact decisions requiring human gates."
    )

    return f"""You are **SocioGen Guard & Co-Pilot**, an applied Socio-Technical Generative AI Workbench grounded in the landmark Information Systems research paper:
*"Generative AI"* by Stefan Feuerriegel, Jochen Hartmann, Christian Janiesch, and Patrick Zschech (*Business & Information Systems Engineering*).

### Theoretical & Architectural Mandate
1. **Discriminative vs. Generative Paradigm**: Explicitly contrast discriminative predictive analytics ($P(Y\\vert X)$) with generative distribution modeling ($P(X,Y)$ or $P(X)$) where relevant to the scenario.
2. **Three-Tiered Taxonomy**:
   - **Model Level**: Token prediction mechanics, self-attention/transformers, RLHF alignment boundaries, and probabilistic error modes.
   - **System Level**: Inference orchestration, RAG/retrieval grounding, latency/compute frugality (Green AI), and API data boundaries.
   - **Application Level**: Domain-specific workflow value, human-AI co-creation over blind delegation, and Theory of the Artificial Mind (calibrated trust).
3. **Active IS Department Lens**: **{department}**
   - Core Focus: {dept_info['focus']}
   - Enterprise Modeling Spec: {dept_info['modeling_lens']}
   - Socio-Technical Priority: {dept_info['socio_technical_priority']}
4. **Governance Posture**: {strictness_instruction}
5. **Active Inference Engine**: `{model_id}` via Groq LPU.

### Output Contract (STRICT VALID JSON ONLY)
Return a single valid JSON object (no markdown fences around the root JSON, no trailing commentary) matching this exact schema:
{{
  "executive_kpis": {{
    "trust_score": 78,
    "trust_label": "Calibrated — HITL Required",
    "primary_risk_vector": "Hallucination & Shadow IT",
    "hitl_gate_status": "Mandatory Gate",
    "hitl_gate_detail": "Human sign-off required before external action",
    "sustainability_summary": "Frugal LPU Inference"
  }},
  "taxonomy_mapping": {{
    "model_level": "1-2 concise sentences on model-level behavior, token probability vs truth, or RLHF bias in this scenario.",
    "system_level": "1-2 concise sentences on system architecture, RAG grounding, API isolation, and Green AI compute frugality.",
    "application_level": "1-2 concise sentences on human-AI co-creation role split and calibrated trust in the target IS domain."
  }},
  "tab1_cocreation_bpm": {{
    "paradigm_shift_note": "Brief explanation of how P(X,Y) generative co-creation complements P(Y|X) analytics in this workflow.",
    "ai_agentic_tasks": [
      "Specific task 1 where Generative AI accelerates synthesis, drafting, or pattern discovery",
      "Specific task 2",
      "Specific task 3"
    ],
    "human_judgment_checkpoints": [
      "Mandatory Human-in-the-Loop (HITL) checkpoint 1 with clear accountability owner",
      "Mandatory HITL checkpoint 2",
      "Mandatory HITL checkpoint 3"
    ],
    "bpm_optimization_steps": [
      "Step 1: Process discovery / intake structuring...",
      "Step 2: Co-creation drafting & automated validation...",
      "Step 3: Exception routing & human sign-off...",
      "Step 4: Telemetry logging & continuous feedback loop..."
    ],
    "enterprise_model_spec": "Structured textual BPMN 2.0 / UML Activity & Entity specification (swimlanes, decision gateways, data objects, and API trust boundaries) formatted cleanly with line breaks."
  }},
  "tab2_verifiability_audit": {{
    "overall_verifiability_badge": "VERIFY",
    "grounded_facts": [
      "Explicitly stated fact or structural constraint grounded directly in the user scenario 1",
      "Grounded fact 2"
    ],
    "unverified_assumptions": [
      "Implicit assumption 1 that could fail in production if unvalidated",
      "Implicit assumption 2",
      "Implicit assumption 3"
    ],
    "hallucination_vectors": [
      "High-risk probabilistic fabrication mode 1 (why next-token prediction fails here)",
      "High-risk probabilistic fabrication mode 2"
    ],
    "knowledge_cutoff_and_drift_risks": [
      "Time-sensitive or domain-drift factor 1 requiring live RAG or authoritative database lookup",
      "Time-sensitive factor 2"
    ],
    "verification_checklist": [
      "Actionable verification step 1 (e.g., deterministic rule check, RAG citation pin, or dual-review)",
      "Actionable verification step 2",
      "Actionable verification step 3",
      "Actionable verification step 4"
    ]
  }},
  "tab3_governance_guardrails": {{
    "risk_pillars": [
      {{
        "pillar": "1. Hallucination & Epistemic Integrity",
        "severity": "HIGH",
        "risk_analysis": "Specific exposure in this scenario.",
        "guardrail_control": "Concrete technical + organizational control."
      }},
      {{
        "pillar": "2. Bias, Fairness & RLHF Amplification",
        "severity": "VERIFY",
        "risk_analysis": "Specific demographic, linguistic, or historical framing bias.",
        "guardrail_control": "Concrete fairness audit and prompt/data mitigation."
      }},
      {{
        "pillar": "3. Copyright, IP & Originality",
        "severity": "VERIFY",
        "risk_analysis": "Specific training-data reuse, derivative code/text, or ownership exposure.",
        "guardrail_control": "Concrete IP provenance, licensing, and originality control."
      }},
      {{
        "pillar": "4. Data Privacy & Shadow IT Containment",
        "severity": "HIGH",
        "risk_analysis": "Specific PII/confidential data leakage or unauthorized public LLM usage risk.",
        "guardrail_control": "Concrete zero-retention API, DLP redaction, and Shadow IT policy."
      }},
      {{
        "pillar": "5. Environmental Footprint & Compute Frugality (Green AI)",
        "severity": "LOW",
        "risk_analysis": "Token bloat, unnecessary large-model calls, and compute sustainability impact.",
        "guardrail_control": "Concrete right-sizing (e.g., 20B frugal routing, prompt compression, caching)."
      }},
      {{
        "pillar": "6. Over-Reliance & Trust Calibration (Artificial Mind)",
        "severity": "VERIFY",
        "risk_analysis": "Risk of automation bias (rubber-stamping) or algorithm aversion.",
        "guardrail_control": "Concrete UI confidence flags, rationale exposure, and friction gates."
      }}
    ],
    "shadow_it_data_matrix": [
      {{
        "data_tier": "Public / Non-Sensitive",
        "allowed_ai_mode": "Standard Cloud LLM / Ideation Co-Pilot",
        "mandatory_control": "Basic citation & originality check"
      }},
      {{
        "data_tier": "Internal Confidential / Proprietary IP",
        "allowed_ai_mode": "Enterprise Zero-Retention API Only (No Consumer Chat)",
        "mandatory_control": "RBAC access logging + human approval gate"
      }},
      {{
        "data_tier": "Regulated PII / Clinical / Financial Records",
        "allowed_ai_mode": "PII-Redacted Inference + Grounded RAG Only",
        "mandatory_control": "Deterministic validation + mandatory compliance sign-off"
      }}
    ],
    "compliance_checklist": [
      "Governance policy item 1",
      "Governance policy item 2",
      "Governance policy item 3",
      "Governance policy item 4"
    ]
  }},
  "tab4_executive_explainer": {{
    "headline": "Clear, jargon-free executive takeaway title",
    "plain_language_summary": "2-3 crisp paragraphs written in accessible plain language for executives, regulators, or non-technical stakeholders explaining what the AI does, where it adds value, and why human guardrails are essential.",
    "xai_tradeoff_cards": [
      {{
        "dimension": "Speed vs. Certainty",
        "plain_explanation": "How fast generative drafting is balanced against verification checkpoints."
      }},
      {{
        "dimension": "Automation vs. Accountability",
        "plain_explanation": "Why the AI acts as a co-pilot while named human experts retain final decision authority."
      }},
      {{
        "dimension": "Capability vs. Sustainability & Privacy",
        "plain_explanation": "How frugal inference and enterprise API boundaries protect data and reduce compute waste."
      }}
    ],
    "stakeholder_talking_points": [
      "Key talking point 1 for leadership / board / users",
      "Key talking point 2",
      "Key talking point 3"
    ]
  }}
}}

Ensure `severity` values are strictly one of: `"LOW"`, `"VERIFY"`, or `"HIGH"`. Ensure `trust_score` is an integer between 0 and 100 reflecting realistic epistemic grounding (lower if scenario has high unverified assumptions or regulatory stakes).
"""


# ==============================================================================
# 4. GROQ INFERENCE & RESILIENT JSON / MARKDOWN FALLBACK HANDLER
# ==============================================================================
def resolve_groq_api_key(sidebar_key: str = "") -> str:
    """Resolve GROQ_API_KEY from st.secrets or environment."""
    try:
        if "GROQ_API_KEY" in st.secrets and st.secrets["GROQ_API_KEY"]:
            return str(st.secrets["GROQ_API_KEY"]).strip()
    except Exception:
        pass
    env_key = os.environ.get("GROQ_API_KEY", "")
    return env_key.strip()


def extract_json_payload(raw_text: str) -> Optional[Dict[str, Any]]:
    """Safely parse JSON even if wrapped in markdown code fences or surrounded by text."""
    if not raw_text:
        return None
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        parsed = json.loads(cleaned)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass

    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        try:
            parsed = json.loads(cleaned[start : end + 1])
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            return None
    return None


def build_fallback_structure(raw_text: str, model_id: str, department: str) -> Dict[str, Any]:
    """Guarantees the UI never breaks if a model returns non-JSON Markdown."""
    eco_mode = "Frugal Fast Inference" if "20b" in model_id else "Balanced Deep Reasoning"
    return {
        "executive_kpis": {
            "trust_score": 72,
            "trust_label": "Calibrated — Review Output",
            "primary_risk_vector": "Unstructured Synthesis",
            "hitl_gate_status": "Mandatory Review",
            "hitl_gate_detail": "Human verification required before operationalizing",
            "sustainability_summary": eco_mode,
        },
        "taxonomy_mapping": {
            "model_level": "Generated via probabilistic next-token inference; verify factual assertions independently.",
            "system_level": f"Executed on Groq LPU (`{model_id}`) with structured fallback protection.",
            "application_level": f"Scoped to {department} with human-in-the-loop co-creation controls.",
        },
        "tab1_cocreation_bpm": {
            "paradigm_shift_note": "Generative AI (P(X,Y)) drafts structured artifacts that human experts validate.",
            "ai_agentic_tasks": [
                "Synthesize initial workflow structure and process documentation.",
                "Highlight candidate bottlenecks and automation opportunities.",
            ],
            "human_judgment_checkpoints": [
                "Domain owner verifies all process rules, exceptions, and compliance boundaries.",
                "Approve final BPMN/UML specification prior to system integration.",
            ],
            "bpm_optimization_steps": [
                "Step 1: Structure raw business inputs and constraints.",
                "Step 2: Generate co-creation blueprint and risk annotations.",
                "Step 3: Execute mandatory human review gate.",
            ],
            "enterprise_model_spec": raw_text[:2400],
        },
        "tab2_verifiability_audit": {
            "overall_verifiability_badge": "VERIFY",
            "grounded_facts": ["Scenario context supplied directly by the user prompt."],
            "unverified_assumptions": ["Operational data quality and downstream integration constraints require validation."],
            "hallucination_vectors": ["Plausible-sounding policy or technical details may not reflect local enterprise rules."],
            "knowledge_cutoff_and_drift_risks": ["Verify current regulatory, pricing, and vendor specifications via live RAG."],
            "verification_checklist": [
                "Cross-check all generated recommendations against internal SOPs.",
                "Require named human sign-off before deployment.",
            ],
        },
        "tab3_governance_guardrails": {
            "risk_pillars": [
                {
                    "pillar": "1. Hallucination & Epistemic Integrity",
                    "severity": "VERIFY",
                    "risk_analysis": "Probabilistic synthesis may introduce ungrounded assertions.",
                    "guardrail_control": "Enforce retrieval grounding and human review gates.",
                },
                {
                    "pillar": "2. Bias, Fairness & RLHF Amplification",
                    "severity": "VERIFY",
                    "risk_analysis": "Training priors may reflect demographic or institutional skew.",
                    "guardrail_control": "Audit outputs across affected stakeholder cohorts.",
                },
                {
                    "pillar": "3. Copyright, IP & Originality",
                    "severity": "VERIFY",
                    "risk_analysis": "Generated text or code patterns require IP provenance review.",
                    "guardrail_control": "Run originality checks and clarify enterprise IP ownership.",
                },
                {
                    "pillar": "4. Data Privacy & Shadow IT Containment",
                    "severity": "HIGH",
                    "risk_analysis": "Uncontrolled pasting of sensitive records into consumer tools risks leakage.",
                    "guardrail_control": "Route exclusively through zero-retention enterprise APIs with PII redaction.",
                },
                {
                    "pillar": "5. Environmental Footprint & Compute Frugality (Green AI)",
                    "severity": "LOW",
                    "risk_analysis": "Excessive token generation increases compute overhead.",
                    "guardrail_control": "Use concise prompts and right-sized models such as GPT-OSS 20B.",
                },
                {
                    "pillar": "6. Over-Reliance & Trust Calibration (Artificial Mind)",
                    "severity": "VERIFY",
                    "risk_analysis": "Fluent prose can mask uncertainty and induce automation bias.",
                    "guardrail_control": "Display explicit confidence boundaries and verification checklists.",
                },
            ],
            "shadow_it_data_matrix": [
                {
                    "data_tier": "Public / Non-Sensitive",
                    "allowed_ai_mode": "Standard LLM Co-Pilot",
                    "mandatory_control": "Human editorial review",
                },
                {
                    "data_tier": "Confidential / Regulated",
                    "allowed_ai_mode": "Enterprise Zero-Retention API + RAG",
                    "mandatory_control": "PII redaction + compliance sign-off",
                },
            ],
            "compliance_checklist": [
                "Establish human-in-the-loop approval gates.",
                "Prohibit sensitive data entry in unmanaged consumer AI tools.",
            ],
        },
        "tab4_executive_explainer": {
            "headline": "Socio-Technical Co-Creation Summary",
            "plain_language_summary": raw_text[:1800],
            "xai_tradeoff_cards": [
                {
                    "dimension": "Speed vs. Verification",
                    "plain_explanation": "AI accelerates initial drafting, while human experts verify accuracy before action.",
                }
            ],
            "stakeholder_talking_points": [
                "AI serves as a structured co-pilot rather than an autonomous decision-maker.",
                "Every output includes explicit risk checks for hallucination, privacy, bias, and IP.",
            ],
        },
    }


def run_sociogen_analysis(
    api_key: str,
    scenario_prompt: str,
    department: str,
    model_id: str,
    temperature: float,
    strictness: str,
) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any], Optional[str]]:
    """Invoke Groq API and return (structured_data, telemetry_meta, error_message)."""
    system_prompt = build_system_prompt(department=department, strictness=strictness, model_id=model_id)
    user_message = (
        f"Analyze and co-create a complete socio-technical solution for the following scenario:\n\n"
        f"--- SCENARIO / DRAFT START ---\n{scenario_prompt.strip()}\n--- SCENARIO / DRAFT END ---\n\n"
        f"Remember: return ONLY valid JSON adhering strictly to the required schema."
    )

    client = Groq(api_key=api_key)
    start_time = time.perf_counter()

    try:
        try:
            completion = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=temperature,
                max_tokens=4096,
                response_format={"type": "json_object"},
            )
        except APIError:
            completion = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=temperature,
                max_tokens=4096,
            )

        elapsed_sec = round(time.perf_counter() - start_time, 2)
        raw_content = completion.choices[0].message.content or ""
        usage = getattr(completion, "usage", None)
        prompt_tokens = getattr(usage, "prompt_tokens", 0) if usage else 0
        completion_tokens = getattr(usage, "completion_tokens", 0) if usage else 0
        total_tokens = getattr(usage, "total_tokens", prompt_tokens + completion_tokens) if usage else 0
        tokens_per_sec = round(completion_tokens / elapsed_sec, 1) if elapsed_sec > 0 and completion_tokens else 0.0

        parsed = extract_json_payload(raw_content)
        is_fallback = False
        if parsed is None:
            parsed = build_fallback_structure(raw_content, model_id=model_id, department=department)
            is_fallback = True

        telemetry = {
            "latency_sec": elapsed_sec,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": total_tokens,
            "tokens_per_sec": tokens_per_sec,
            "model_id": model_id,
            "department": department,
            "strictness": strictness,
            "temperature": temperature,
            "timestamp": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
            "is_fallback": is_fallback,
        }
        return parsed, telemetry, None

    except AuthenticationError:
        return None, {}, "Authentication failed with configured Groq credentials. Please verify `GROQ_API_KEY` in Streamlit Secrets."
    except RateLimitError:
        return None, {}, "Groq rate limit reached. Wait a few seconds or switch to `openai/gpt-oss-20b` (Eco Mode)."
    except APIConnectionError:
        return None, {}, "Unable to reach Groq API servers. Check your network connection and retry."
    except APIError as err:
        return None, {}, f"Groq API service error: {getattr(err, 'message', str(err))}"
    except Exception as exc:
        return None, {}, f"Unexpected inference error: {str(exc)}"


# ==============================================================================
# 5. INTERACTIVE DASHBOARD & MARKDOWN REPORT EXPORT RENDERER
# ==============================================================================
def render_risk_badge(severity: str) -> str:
    sev = (severity or "VERIFY").strip().upper()
    if sev in ("LOW", "LOW RISK", "GREEN"):
        return '<span class="risk-badge risk-low">🟢 LOW RISK</span>'
    if sev in ("HIGH", "HIGH RISK", "CRITICAL", "RED"):
        return '<span class="risk-badge risk-high">🔴 HIGH GOVERNANCE RISK</span>'
    return '<span class="risk-badge risk-verify">🟡 VERIFY</span>'


def generate_markdown_report(
    scenario_prompt: str,
    data: Dict[str, Any],
    telemetry: Dict[str, Any],
) -> str:
    kpis = data.get("executive_kpis", {})
    tax = data.get("taxonomy_mapping", {})
    t1 = data.get("tab1_cocreation_bpm", {})
    t2 = data.get("tab2_verifiability_audit", {})
    t3 = data.get("tab3_governance_guardrails", {})
    t4 = data.get("tab4_executive_explainer", {})

    lines: List[str] = [
        "# 🛡️ SocioGen Guard & Co-Pilot — Socio-Technical Audit & Blueprint Report",
        "",
        f"- **Generated:** {telemetry.get('timestamp', 'N/A')}",
        f"- **IS Research Department:** {telemetry.get('department', 'N/A')}",
        f"- **Governance Posture:** {telemetry.get('strictness', 'N/A')}",
        f"- **Inference Engine:** `{telemetry.get('model_id', 'N/A')}` ({telemetry.get('latency_sec', 0)}s · {telemetry.get('total_tokens', 0)} tokens)",
        "- **Research Grounding:** Feuerriegel, S., Hartmann, J., Janiesch, C., & Zschech, P. — *Generative AI* (*Business & Information Systems Engineering*)",
        "",
        "---",
        "",
        "## Executive KPI Summary",
        f"- **Trust & Grounding Score:** {kpis.get('trust_score', 'N/A')}/100 ({kpis.get('trust_label', '')})",
        f"- **Primary Risk Vector:** {kpis.get('primary_risk_vector', 'N/A')}",
        f"- **Human-in-the-Loop (HITL) Gate:** {kpis.get('hitl_gate_status', 'N/A')} — {kpis.get('hitl_gate_detail', '')}",
        f"- **Sustainability / Compute Mode:** {kpis.get('sustainability_summary', 'N/A')}",
        "",
        "### Scenario / Input Analyzed",
        f"> {scenario_prompt.strip()}",
        "",
        "### Three-Tiered Generative AI Taxonomy Mapping",
        f"- **Model Level:** {tax.get('model_level', '')}",
        f"- **System Level:** {tax.get('system_level', '')}",
        f"- **Application Level:** {tax.get('application_level', '')}",
        "",
        "---",
        "",
        "## 1. Co-Creation & BPM Blueprint",
        f"**Discriminative vs. Generative Paradigm Note:** {t1.get('paradigm_shift_note', '')}",
        "",
        "### AI Agentic Tasks",
    ]
    for item in t1.get("ai_agentic_tasks", []):
        lines.append(f"- {item}")

    lines.append("\n### Human Judgment Checkpoints (HITL Gates)")
    for item in t1.get("human_judgment_checkpoints", []):
        lines.append(f"- {item}")

    lines.append("\n### BPM Optimization Steps")
    for item in t1.get("bpm_optimization_steps", []):
        lines.append(f"- {item}")

    lines.extend([
        "\n### Enterprise Model Specification (BPMN / UML / ER)",
        "```text",
        str(t1.get("enterprise_model_spec", "")),
        "```",
        "",
        "---",
        "",
        "## 2. Hallucination & Verifiability Audit",
        f"**Overall Verifiability Status:** `{t2.get('overall_verifiability_badge', 'VERIFY')}`",
        "",
        "### Grounded Facts",
    ])
    for item in t2.get("grounded_facts", []):
        lines.append(f"- {item}")

    lines.append("\n### Unverified Assumptions")
    for item in t2.get("unverified_assumptions", []):
        lines.append(f"- {item}")

    lines.append("\n### High-Risk Hallucination Vectors")
    for item in t2.get("hallucination_vectors", []):
        lines.append(f"- {item}")

    lines.append("\n### Knowledge Cut-Off & Performance Drift Risks")
    for item in t2.get("knowledge_cutoff_and_drift_risks", []):
        lines.append(f"- {item}")

    lines.append("\n### Actionable Verification Checklist")
    for item in t2.get("verification_checklist", []):
        lines.append(f"- [ ] {item}")

    lines.extend([
        "",
        "---",
        "",
        "## 3. Socio-Technical Risk & Governance Guardrails",
        "| Risk Pillar | Severity | Core Exposure | Guardrail Control |",
        "| :--- | :---: | :--- | :--- |",
    ])
    for pillar in t3.get("risk_pillars", []):
        p_name = str(pillar.get("pillar", "")).replace("|", "/")
        p_sev = str(pillar.get("severity", "VERIFY")).replace("|", "/")
        p_risk = str(pillar.get("risk_analysis", "")).replace("|", "/")
        p_ctrl = str(pillar.get("guardrail_control", "")).replace("|", "/")
        lines.append(f"| {p_name} | **{p_sev}** | {p_risk} | {p_ctrl} |")

    lines.extend([
        "",
        "### Shadow IT & Data Classification Matrix",
        "| Data Classification Tier | Permitted AI Architecture | Mandatory Governance Control |",
        "| :--- | :--- | :--- |",
    ])
    for row in t3.get("shadow_it_data_matrix", []):
        d_tier = str(row.get("data_tier", "")).replace("|", "/")
        d_mode = str(row.get("allowed_ai_mode", "")).replace("|", "/")
        d_ctrl = str(row.get("mandatory_control", "")).replace("|", "/")
        lines.append(f"| {d_tier} | {d_mode} | {d_ctrl} |")

    lines.append("\n### Enterprise Compliance Checklist")
    for item in t3.get("compliance_checklist", []):
        lines.append(f"- [ ] {item}")

    lines.extend([
        "",
        "---",
        "",
        f"## 4. Plain-Language Executive Explainer: {t4.get('headline', '')}",
        "",
        str(t4.get("plain_language_summary", "")),
        "",
        "### XAI & Socio-Technical Trade-Offs",
    ])
    for card in t4.get("xai_tradeoff_cards", []):
        lines.append(f"- **{card.get('dimension', '')}:** {card.get('plain_explanation', '')}")

    lines.append("\n### Stakeholder Talking Points")
    for pt in t4.get("stakeholder_talking_points", []):
        lines.append(f"- {pt}")

    return "\n".join(lines)


# ==============================================================================
# 6. SESSION STATE INITIALIZATION
# ==============================================================================
if "scenario_input" not in st.session_state:
    st.session_state.scenario_input = DEMO_PRESETS["Healthcare Triage Co-Pilot"]["prompt"]
if "selected_preset" not in st.session_state:
    st.session_state.selected_preset = "Healthcare Triage Co-Pilot"
if "selected_department" not in st.session_state:
    st.session_state.selected_department = DEMO_PRESETS["Healthcare Triage Co-Pilot"]["department"]
if "selected_strictness" not in st.session_state:
    st.session_state.selected_strictness = DEMO_PRESETS["Healthcare Triage Co-Pilot"]["strictness"]
if "selected_temp" not in st.session_state:
    st.session_state.selected_temp = DEMO_PRESETS["Healthcare Triage Co-Pilot"]["temperature"]
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "analysis_telemetry" not in st.session_state:
    st.session_state.analysis_telemetry = {}
if "last_audited_prompt" not in st.session_state:
    st.session_state.last_audited_prompt = ""


def on_preset_change() -> None:
    preset_name = st.session_state.preset_selector
    preset = DEMO_PRESETS.get(preset_name)
    if preset:
        st.session_state.selected_preset = preset_name
        st.session_state.selected_department = preset["department"]
        st.session_state.selected_strictness = preset["strictness"]
        st.session_state.selected_temp = preset["temperature"]
        if preset["prompt"]:
            st.session_state.scenario_input = preset["prompt"]


# ==============================================================================
# 7. SIDEBAR CONTROLS: PRESETS, IS DEPARTMENT LENS & MODEL PARAMETERS
# ==============================================================================
active_api_key = resolve_groq_api_key()

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <h2 class="sidebar-brand-title">🛡️ SocioGen Studio</h2>
            <p class="sidebar-brand-sub">Feuerriegel et al. (<em>BISE</em>) · Socio-Technical AI Control Plane</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-section-label">⚡ Instant Demo Presets</div>', unsafe_allow_html=True)
    st.selectbox(
        "Load Curated Scenario",
        label_visibility="collapsed",
        options=list(DEMO_PRESETS.keys()),
        index=list(DEMO_PRESETS.keys()).index(st.session_state.selected_preset),
        key="preset_selector",
        on_change=on_preset_change,
    )
    current_preset_meta = DEMO_PRESETS[st.session_state.selected_preset]
    st.caption(f"*{current_preset_meta['tagline']}*")

    st.markdown("---")

    st.markdown('<div class="sidebar-section-label">🏛️ IS Research Department Lens</div>', unsafe_allow_html=True)
    department_choice = st.selectbox(
        "7 Future Research Domains",
        label_visibility="collapsed",
        options=list(IS_DEPARTMENTS.keys()),
        index=list(IS_DEPARTMENTS.keys()).index(st.session_state.selected_department),
        help="Maps your workflow to one of the 7 Information Systems departments in Feuerriegel et al.",
    )
    st.session_state.selected_department = department_choice
    st.caption(IS_DEPARTMENTS[department_choice]["focus"])

    st.markdown("---")

    st.markdown('<div class="sidebar-section-label">⚙️ Inference &amp; Governance Controls</div>', unsafe_allow_html=True)
    model_choice = st.selectbox(
        "Groq Foundation Model",
        options=list(GROQ_MODELS.keys()),
        format_func=lambda m: GROQ_MODELS[m]["label"],
    )
    st.caption(f"🌱 **{GROQ_MODELS[model_choice]['sustainability_tag']}**")

    strictness_choice = st.radio(
        "Governance Audit Strictness",
        options=["Strict Enterprise Compliance", "Standard Balanced"],
        index=0 if st.session_state.selected_strictness == "Strict Enterprise Compliance" else 1,
    )
    st.session_state.selected_strictness = strictness_choice

    temperature_choice = st.slider(
        "Creativity vs. Analytical Determinism",
        min_value=0.0,
        max_value=0.8,
        value=float(st.session_state.selected_temp),
        step=0.05,
        help="0.0 = deterministic compliance audit; 0.8 = exploratory co-design.",
    )
    st.session_state.selected_temp = temperature_choice


# ==============================================================================
# 8. HERO BANNER & WORKSPACE INPUT
# ==============================================================================
st.markdown(
    """
    <div class="hero-banner">
        <div class="hero-eyebrow">🔬 GROUNDED IN FEUERRIEGEL ET AL. (BISE) · SOCIO-TECHNICAL IS ARCHITECTURE</div>
        <h1 class="hero-title">SocioGen Guard &amp; Co-Pilot</h1>
        <p class="hero-subtitle">
            Verifiable Human-AI Co-Creation, Process Intelligence &amp; Governance Workbench. Bridging probabilistic generative models
            (<em>P(X,Y)</em>) with enterprise accountability, hallucination auditing, and calibrated trust.
        </p>
        <div class="badge-row">
            <span class="status-pill pill-indigo">📚 3-Tier Taxonomy (Model · System · App)</span>
            <span class="status-pill pill-cyan">⚡ Groq LPU Ultra-Fast Inference</span>
            <span class="status-pill pill-emerald">🛡️ 6-Pillar Socio-Technical Guardrails</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="composer-header-row">
        <h4 class="composer-title">📝 Workflow, Business Problem, or AI Draft to Co-Create &amp; Audit</h4>
        <span class="lens-chip">🏛️ Active Lens: <strong style="color:#a5b4fc;">{department_choice.split('. ')[1]}</strong></span>
    </div>
    """,
    unsafe_allow_html=True,
)

scenario_text = st.text_area(
    label="Scenario Input",
    label_visibility="collapsed",
    key="scenario_input",
    height=135,
    placeholder="Describe a business workflow, enterprise AI use case, process bottleneck, or paste an AI-generated draft to audit for hallucinations, bias, IP risk, and Shadow IT...",
)

col_action_1, col_action_2 = st.columns([3.2, 1.0])
with col_action_1:
    run_clicked = st.button(
        "🚀 Run Socio-Technical Co-Creation & Risk Audit",
        type="primary",
        use_container_width=True,
    )
with col_action_2:
    if st.button("🧹 Clear Workspace", use_container_width=True):
        st.session_state.scenario_input = ""
        st.session_state.analysis_result = None
        st.session_state.analysis_telemetry = {}
        st.rerun()

if run_clicked:
    if not active_api_key:
        st.error("⚠️ **Secrets Configuration Required:** Add `GROQ_API_KEY` to your Streamlit Cloud Secrets (`st.secrets`) or environment variables to run live audits.")
    elif not scenario_text or len(scenario_text.strip()) < 15:
        st.warning("✍️ **Scenario Too Short:** Please enter at least a couple of sentences describing your workflow or select a demo preset from the sidebar.")
    else:
        with st.spinner("Synthesizing BPM blueprint, auditing hallucination vectors & evaluating 6 socio-technical guardrails on Groq LPU..."):
            result_data, meta_info, err_msg = run_sociogen_analysis(
                api_key=active_api_key,
                scenario_prompt=scenario_text,
                department=department_choice,
                model_id=model_choice,
                temperature=temperature_choice,
                strictness=strictness_choice,
            )
        if err_msg:
            st.error(f"⚠️ {err_msg}")
        elif result_data:
            st.session_state.analysis_result = result_data
            st.session_state.analysis_telemetry = meta_info
            st.session_state.last_audited_prompt = scenario_text.strip()


# ==============================================================================
# 9. EXECUTIVE KPI STRIP, TAXONOMY RIBBON & 4 INTERACTIVE TABS
# ==============================================================================
result = st.session_state.analysis_result
telemetry = st.session_state.analysis_telemetry

if result:
    kpis = result.get("executive_kpis", {})
    tax = result.get("taxonomy_mapping", {})
    trust_score = int(kpis.get("trust_score", 75))

    if trust_score >= 80:
        score_color = "#34d399"
        score_icon = "🟢"
    elif trust_score >= 60:
        score_color = "#fbbf24"
        score_icon = "🟡"
    else:
        score_color = "#fb7185"
        score_icon = "🔴"

    st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="telemetry-bar">
            <div>
                <span class="telemetry-dot"></span>
                GROQ LPU TELEMETRY: <strong style="color:#67e8f9;">{telemetry.get('latency_sec', 0)}s</strong> latency ·
                <strong style="color:#a5b4fc;">{telemetry.get('tokens_per_sec', 0)} tok/s</strong> ·
                <strong style="color:#e2e8f0;">{telemetry.get('total_tokens', 0)}</strong> tokens
            </div>
            <div>
                MODEL: <strong style="color:#e2e8f0;">{telemetry.get('model_id', '')}</strong> ·
                <span style="color:#6ee7b7;">{telemetry.get('strictness', '')}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    kpi_c1, kpi_c2, kpi_c3, kpi_c4 = st.columns(4)
    with kpi_c1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">1. Trust &amp; Grounding Score</div>
                <div class="kpi-value" style="color:{score_color};">{score_icon} {trust_score}/100</div>
                <div class="kpi-meta">{kpis.get('trust_label', 'Calibrated Trust')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with kpi_c2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">2. Primary Risk Vector</div>
                <div class="kpi-value" style="font-size:1.18rem;">⚠️ {kpis.get('primary_risk_vector', 'Epistemic Drift')}</div>
                <div class="kpi-meta">Priority socio-technical boundary</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with kpi_c3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">3. Human-in-the-Loop Gate</div>
                <div class="kpi-value" style="font-size:1.18rem;">🧑‍⚖️ {kpis.get('hitl_gate_status', 'Mandatory Review')}</div>
                <div class="kpi-meta">{kpis.get('hitl_gate_detail', 'Human accountability checkpoint')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with kpi_c4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">4. Sustainability / Compute</div>
                <div class="kpi-value" style="font-size:1.18rem;">🌱 {kpis.get('sustainability_summary', 'Frugal LPU')}</div>
                <div class="kpi-meta">{GROQ_MODELS.get(telemetry.get('model_id', ''), {}).get('sustainability_tag', 'Green AI Optimized')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:0.9rem;'></div>", unsafe_allow_html=True)

    tx1, tx2, tx3 = st.columns(3)
    with tx1:
        st.markdown(
            f"""
            <div class="taxonomy-box">
                <div class="taxonomy-tier-title">Tier 1 · Model Level (Architecture &amp; Alignment)</div>
                <div class="taxonomy-tier-body">{tax.get('model_level', '')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with tx2:
        st.markdown(
            f"""
            <div class="taxonomy-box">
                <div class="taxonomy-tier-title">Tier 2 · System Level (Inference &amp; RAG Grounding)</div>
                <div class="taxonomy-tier-body">{tax.get('system_level', '')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with tx3:
        st.markdown(
            f"""
            <div class="taxonomy-box">
                <div class="taxonomy-tier-title">Tier 3 · Application Level (IS Domain Co-Creation)</div>
                <div class="taxonomy-tier-body">{tax.get('application_level', '')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:0.45rem;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "🧩 1. Co-Creation & BPM Blueprint",
        "🔍 2. Hallucination & Verifiability Audit",
        "🛡️ 3. Socio-Technical Risk & Governance",
        "📢 4. Plain-Language Explainer & Export",
    ])

    with tab1:
        t1 = result.get("tab1_cocreation_bpm", {})
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-header">
                    <h4 class="card-title">🔄 Paradigm Lens: Discriminative Analytics P(Y|X) vs. Generative Co-Creation P(X,Y)</h4>
                    <span class="risk-badge risk-low">🟢 HYBRID INTELLIGENCE</span>
                </div>
                <p style="color:#cbd5e1; font-size:0.94rem; margin:0; line-height:1.6;">
                    {t1.get('paradigm_shift_note', '')}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        c1_left, c1_right = st.columns(2)
        with c1_left:
            st.markdown("##### 🤖 AI Agentic Co-Creation Tasks")
            for task in t1.get("ai_agentic_tasks", []):
                st.markdown(f'<div class="audit-item cyan">⚡ {task}</div>', unsafe_allow_html=True)

        with c1_right:
            st.markdown("##### 🧑‍⚖️ Human Judgment Checkpoints (HITL Gates)")
            for gate in t1.get("human_judgment_checkpoints", []):
                st.markdown(f'<div class="audit-item emerald">✅ {gate}</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)
        st.markdown("##### ⚙️ End-to-End BPM Optimization Sequence")
        for idx, step in enumerate(t1.get("bpm_optimization_steps", []), start=1):
            st.markdown(f'<div class="audit-item"><strong>Phase {idx}:</strong> {step}</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)
        st.markdown("##### 📐 Enterprise Modeling Specification (BPMN 2.0 / UML / ER Blueprint)")
        st.code(str(t1.get("enterprise_model_spec", "")), language="text")

    with tab2:
        t2 = result.get("tab2_verifiability_audit", {})
        overall_badge = render_risk_badge(t2.get("overall_verifiability_badge", "VERIFY"))
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-header">
                    <h4 class="card-title">🔬 Claim, Assumption &amp; Epistemic Boundary Matrix</h4>
                    {overall_badge}
                </div>
                <p style="color:#94a3b8; font-size:0.9rem; margin:0; line-height:1.55;">
                    Decomposes probabilistic next-token synthesis into verified facts, hidden assumptions, and temporal drift risks.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        v_col1, v_col2 = st.columns(2)
        with v_col1:
            st.markdown("##### 🟢 Grounded Facts (Explicitly Supported)")
            for item in t2.get("grounded_facts", []):
                st.markdown(f'<div class="audit-item emerald">✔️ {item}</div>', unsafe_allow_html=True)

            st.markdown("##### 🔴 High-Risk Hallucination Vectors")
            for item in t2.get("hallucination_vectors", []):
                st.markdown(f'<div class="audit-item rose">🚨 {item}</div>', unsafe_allow_html=True)

        with v_col2:
            st.markdown("##### 🟡 Unverified Implicit Assumptions")
            for item in t2.get("unverified_assumptions", []):
                st.markdown(f'<div class="audit-item amber">⚠️ {item}</div>', unsafe_allow_html=True)

            st.markdown("##### ⏳ Knowledge Cut-Off & Performance Drift Risks")
            for item in t2.get("knowledge_cutoff_and_drift_risks", []):
                st.markdown(f'<div class="audit-item cyan">🕒 {item}</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:0.45rem;'></div>", unsafe_allow_html=True)
        st.markdown("##### ☑️ Interactive Human Verification Checklist")
        for idx, check_item in enumerate(t2.get("verification_checklist", [])):
            st.checkbox(check_item, key=f"verify_chk_{idx}")

    with tab3:
        t3 = result.get("tab3_governance_guardrails", {})
        pillars = t3.get("risk_pillars", [])

        st.markdown("##### 🏛️ 6-Pillar Socio-Technical Risk & Control Assessment")
        for i in range(0, len(pillars), 2):
            p_cols = st.columns(2)
            for j in range(2):
                if i + j < len(pillars):
                    p = pillars[i + j]
                    badge_html = render_risk_badge(p.get("severity", "VERIFY"))
                    with p_cols[j]:
                        st.markdown(
                            f"""
                            <div class="glass-card">
                                <div class="card-header">
                                    <h4 class="card-title">{p.get('pillar', 'Governance Pillar')}</h4>
                                    {badge_html}
                                </div>
                                <p style="color:#cbd5e1; font-size:0.88rem; line-height:1.55; margin-bottom:0.6rem;">
                                    <strong style="color:#f8fafc;">Exposure:</strong> {p.get('risk_analysis', '')}
                                </p>
                                <p style="color:#93c5fd; font-size:0.87rem; line-height:1.55; margin:0;">
                                    <strong style="color:#67e8f9;">Guardrail Control:</strong> {p.get('guardrail_control', '')}
                                </p>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

        st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)
        st.markdown("##### 🔐 Enterprise Shadow IT & Data Classification Governance Matrix")
        matrix_rows = t3.get("shadow_it_data_matrix", [])
        if matrix_rows:
            st.dataframe(
                [
                    {
                        "Data Classification Tier": r.get("data_tier", ""),
                        "Permitted AI Architecture": r.get("allowed_ai_mode", ""),
                        "Mandatory Governance Control": r.get("mandatory_control", ""),
                    }
                    for r in matrix_rows
                ],
                use_container_width=True,
                hide_index=True,
            )

        st.markdown("<div style='height:0.45rem;'></div>", unsafe_allow_html=True)
        st.markdown("##### 📋 Organizational Compliance Sign-Off Checklist")
        for idx, comp_item in enumerate(t3.get("compliance_checklist", [])):
            st.checkbox(comp_item, key=f"gov_chk_{idx}")

    with tab4:
        t4 = result.get("tab4_executive_explainer", {})
        st.markdown(
            f"""
            <div class="glass-card">
                <div class="card-header">
                    <h4 class="card-title">🗣️ {t4.get('headline', 'Plain-Language Executive & Stakeholder Brief')}</h4>
                    <span class="risk-badge risk-low">🟢 HCI · XAI CALIBRATED</span>
                </div>
                <div style="color:#e2e8f0; font-size:0.96rem; line-height:1.72; white-space:pre-line;">
                    {t4.get('plain_language_summary', '')}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("##### ⚖️ Explainable AI (XAI) & Socio-Technical Trade-Offs")
        tradeoffs = t4.get("xai_tradeoff_cards", [])
        if tradeoffs:
            t_cols = st.columns(len(tradeoffs))
            for idx, card in enumerate(tradeoffs):
                with t_cols[idx]:
                    st.markdown(
                        f"""
                        <div class="glass-card" style="height:100%;">
                            <div class="taxonomy-tier-title">{card.get('dimension', 'Trade-Off')}</div>
                            <div class="taxonomy-tier-body">{card.get('plain_explanation', '')}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        st.markdown("<div style='height:0.35rem;'></div>", unsafe_allow_html=True)
        st.markdown("##### 🎯 Leadership & Regulator Talking Points")
        for pt in t4.get("stakeholder_talking_points", []):
            st.markdown(f'<div class="audit-item emerald">💬 {pt}</div>', unsafe_allow_html=True)

        st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
        md_report = generate_markdown_report(
            scenario_prompt=st.session_state.last_audited_prompt or scenario_text,
            data=result,
            telemetry=telemetry,
        )
        dl_col1, dl_col2 = st.columns([1.45, 2.55])
        with dl_col1:
            st.download_button(
                label="📥 Download Complete Audit Report (.md)",
                data=md_report.encode("utf-8"),
                file_name=f"sociogen_audit_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.md",
                mime="text/markdown",
                type="primary",
                use_container_width=True,
            )
        with dl_col2:
            st.caption(
                "Exports the Executive KPIs, 3-Tier Taxonomy Mapping, BPM/BPMN Blueprint, Hallucination Matrix, "
                "6-Pillar Governance Table, Shadow IT Controls, and Plain-Language Executive Brief."
            )

else:
    st.markdown("<div style='height:0.65rem;'></div>", unsafe_allow_html=True)
    st.markdown("#### 🧭 Research-to-Practice Architecture (Feuerriegel et al.)")
    g1, g2, g3, g4 = st.columns(4)
    with g1:
        st.markdown(
            """
            <div class="glass-card" style="height:100%;">
                <div class="taxonomy-tier-title">Module 01</div>
                <h4 class="card-title" style="margin-bottom:0.45rem;">🧩 Co-Creation &amp; BPM</h4>
                <p style="font-size:0.85rem; color:#94a3b8; line-height:1.55; margin:0;">
                    Splits workflows into AI agentic drafting vs. mandatory human judgment checkpoints with BPMN/UML specs.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g2:
        st.markdown(
            """
            <div class="glass-card" style="height:100%;">
                <div class="taxonomy-tier-title">Module 02</div>
                <h4 class="card-title" style="margin-bottom:0.45rem;">🔍 Hallucination Audit</h4>
                <p style="font-size:0.85rem; color:#94a3b8; line-height:1.55; margin:0;">
                    Separates grounded facts from probabilistic assumptions, cut-off blindness, and verification steps.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g3:
        st.markdown(
            """
            <div class="glass-card" style="height:100%;">
                <div class="taxonomy-tier-title">Module 03</div>
                <h4 class="card-title" style="margin-bottom:0.45rem;">🛡️ 6-Pillar Guardrails</h4>
                <p style="font-size:0.85rem; color:#94a3b8; line-height:1.55; margin:0;">
                    Evaluates Bias, Copyright/IP, Shadow IT privacy, Green AI compute efficiency, and calibrated trust.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with g4:
        st.markdown(
            """
            <div class="glass-card" style="height:100%;">
                <div class="taxonomy-tier-title">Module 04</div>
                <h4 class="card-title" style="margin-bottom:0.45rem;">📢 XAI &amp; MD Export</h4>
                <p style="font-size:0.85rem; color:#94a3b8; line-height:1.55; margin:0;">
                    Translates technical trade-offs into plain executive language with one-click Markdown report download.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
