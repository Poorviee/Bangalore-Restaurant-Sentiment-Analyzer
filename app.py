import re
import math
import html
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Bangalore Restaurant Sentiment Analyzer",
    page_icon="🍽️",
    layout="wide"
)


# =========================================================
# PREMIUM CUSTOMER-FACING UI THEME
# =========================================================

st.markdown(
    """
    <style>
    :root {
        --cream: #FBF7F0;
        --paper: #FFFFFF;
        --ink: #292321;
        --muted: #766B65;
        --wine: #702D3B;
        --wine-dark: #4D1F2A;
        --coral: #D9795F;
        --gold: #D7A85B;
        --line: #EDE3D8;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 2%, rgba(217,121,95,.10), transparent 24rem),
            radial-gradient(circle at 95% 10%, rgba(215,168,91,.12), transparent 22rem),
            var(--cream);
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stHeader"] {
        background: rgba(251,247,240,.88);
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1240px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: var(--ink);
        font-family: 'Playfair Display', Georgia, serif !important;
        letter-spacing: -.4px;
    }

    h1 { font-size: clamp(2.1rem, 4vw, 3.4rem) !important; }
    h2 { font-size: clamp(1.55rem, 2.5vw, 2.15rem) !important; }
    h3 { font-size: 1.35rem !important; }

    p, label, [data-testid="stMarkdownContainer"] {
        font-family: 'DM Sans', sans-serif;
    }

    [data-testid="stCaptionContainer"] {
        color: var(--muted);
    }

    hr {
        border-color: var(--line) !important;
        margin: 1.8rem 0 !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stMetric"],
    div[data-testid="stDataFrame"],
    div[data-testid="stTable"] {
        border-radius: 18px;
    }

    [data-testid="stMetric"] {
        background: var(--paper);
        border: 1px solid var(--line);
        padding: 18px 20px;
        box-shadow: 0 8px 24px rgba(69,42,31,.045);
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted);
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: var(--wine);
        font-weight: 700;
    }

    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background: #fff;
        border: 1px solid #E6D8CC;
        border-radius: 12px;
        min-height: 48px;
    }

    div[data-baseweb="select"] > div:focus-within,
    div[data-baseweb="input"] > div:focus-within {
        border-color: var(--coral);
        box-shadow: 0 0 0 2px rgba(217,121,95,.15);
    }

    .stButton > button {
        border-radius: 12px;
        min-height: 46px;
        font-weight: 700;
        border: 1px solid #E4D5CA;
        transition: all .18s ease;
    }

    .stButton > button[kind="primary"] {
        background: var(--wine);
        color: white;
        border-color: var(--wine);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        border-color: var(--coral);
        box-shadow: 0 8px 18px rgba(112,45,59,.12);
    }

    [data-testid="stAlert"] {
        border-radius: 14px;
        border: 1px solid var(--line);
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        background: white;
        box-shadow: 0 8px 24px rgba(69,42,31,.04);
        overflow: hidden;
    }

    .hero-wrap {
        position: relative;
        overflow: hidden;
        border-radius: 26px;
        padding: clamp(28px, 5vw, 58px);
        margin: 8px 0 28px 0;
        color: white;
        background: linear-gradient(115deg, #4D1F2A 0%, #702D3B 58%, #A94F4D 100%);
        box-shadow: 0 18px 45px rgba(77,31,42,.18);
    }

    .hero-wrap:after {
        content: "✦";
        position: absolute;
        right: 7%;
        top: -38px;
        font-size: 220px;
        line-height: 1;
        color: rgba(255,255,255,.08);
        transform: rotate(12deg);
    }

    .hero-kicker {
        color: #F3C99D;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2.5px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .hero-title {
        color: #FFF9F1;
        font-family: 'Playfair Display', Georgia, serif;
        font-size: clamp(32px, 5vw, 54px);
        line-height: 1.08;
        font-weight: 800;
        max-width: 760px;
        margin-bottom: 14px;
    }

    .hero-copy {
        color: rgba(255,249,241,.84);
        font-size: 16px;
        max-width: 650px;
        line-height: 1.7;
    }

    .hero-pill {
        display: inline-block;
        margin-top: 22px;
        padding: 8px 13px;
        border: 1px solid rgba(255,255,255,.25);
        border-radius: 99px;
        color: #FFF1DE;
        font-size: 12px;
        letter-spacing: .3px;
        background: rgba(255,255,255,.08);
    }

    .section-kicker {
        color: var(--coral);
        text-transform: uppercase;
        font-size: 11px;
        letter-spacing: 2px;
        font-weight: 700;
        margin-bottom: 4px;
    }

    .search-card {
        background: rgba(255,255,255,.92);
        border: 1px solid var(--line);
        border-radius: 20px;
        padding: 24px 18px;
        min-height: 178px;
        text-align: center;
        box-shadow: 0 10px 28px rgba(69,42,31,.055);
        transition: transform .2s ease, box-shadow .2s ease;
    }

    .search-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 16px 34px rgba(69,42,31,.10);
    }

    .search-card.selected {
        border: 2px solid var(--wine);
        background: #FFF9F4;
        box-shadow: 0 12px 28px rgba(112,45,59,.10);
    }

    .search-card-icon { font-size: 38px; margin-bottom: 10px; }
    .search-card-title { font-size: 19px; font-weight: 700; color: var(--wine); }
    .search-card-copy { font-size: 13px; color: var(--muted); margin-top: 8px; line-height: 1.5; }
    .search-card-state { font-size: 11px; font-weight: 700; color: var(--coral); margin-top: 12px; }


    /* PREMIUM RESTAURANT CARDS */
    .restaurant-card {
        background: linear-gradient(145deg, #FFFFFF, #FFF9F4);
        border: 1px solid #EADBD0;
        border-radius: 20px;
        padding: 22px;
        margin: 8px 0 14px;
        box-shadow: 0 10px 26px rgba(77,31,42,.07);
        transition: transform .2s ease, box-shadow .2s ease;
        min-height: 190px;
    }
    .restaurant-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 16px 32px rgba(77,31,42,.13);
        border-color: #D9A99A;
    }
    .restaurant-card-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
        margin-bottom: 14px;
    }
    .restaurant-rank {
        background: #F5E5DC;
        color: #702D3B;
        border-radius: 999px;
        padding: 7px 12px;
        font-size: 11px;
        font-weight: 800;
    }
    .restaurant-score {
        color: #702D3B;
        background: #F9EDE7;
        border: 1px solid #EED9CE;
        border-radius: 12px;
        padding: 8px 12px;
        font-weight: 800;
        font-size: 14px;
        white-space: nowrap;
    }
    .restaurant-name {
        color: #35252A;
        font-size: 19px;
        font-weight: 800;
        line-height: 1.3;
        margin-bottom: 6px;
        overflow-wrap: anywhere;
    }
    .restaurant-location {
        color: #82736C;
        font-size: 13px;
        margin-bottom: 15px;
    }
    .restaurant-card-stats {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 14px;
    }
    .restaurant-chip {
        background: #F5F0EA;
        color: #62534D;
        border: 1px solid #EEE4DA;
        border-radius: 999px;
        padding: 7px 10px;
        font-size: 11px;
        font-weight: 700;
    }
    .restaurant-chip.positive {
        background: #E6F4EA;
        color: #24643D;
    }
    .restaurant-chip.rating {
        background: #FFF3D8;
        color: #795A16;
    }
    .progress-track {
        height: 8px;
        width: 100%;
        border-radius: 999px;
        background: #F0E7E0;
        overflow: hidden;
        margin-top: 7px;
    }
    .progress-fill {
        height: 8px;
        border-radius: 999px;
        background: linear-gradient(90deg, #D9795F, #16A36A);
    }
    .card-progress-label {
        display: flex;
        justify-content: space-between;
        color: #82736C;
        font-size: 10px;
        font-weight: 700;
    }
    .table-intro {
        color: #82736C;
        font-size: 13px;
        margin-bottom: 15px;
    }

    @media (max-width: 700px) {
        [data-testid="stMainBlockContainer"] {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        .hero-wrap { border-radius: 18px; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

BASE_DIR = Path(__file__).resolve().parent

SENTIMENT_FILE = BASE_DIR / "bangalore_sentiment_results.csv"
SWIGGY_FILE = BASE_DIR / "swiggy_cleaned.csv"
EXTRACTED_FILE = BASE_DIR / "extracted_bangalore_reviews.csv"

SENTIMENTS = ["Positive", "Neutral", "Negative"]

COLORS = {
    "Positive": "#16A36A",
    "Neutral": "#E5AD35",
    "Negative": "#DC6464"
}


def normalize_key(value):
    value = str(value).lower().strip()
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def normalize_series(series):
    """Vectorized equivalent of normalize_key for large dataframe columns."""
    return (
        series.fillna("").astype(str).str.lower().str.strip()
        .str.replace(r"[^a-z0-9]+", " ", regex=True)
        .str.replace(r"\s+", " ", regex=True).str.strip()
    )


# =========================================================
# 2. LOAD SENTIMENT DATA
# =========================================================

@st.cache_data(show_spinner="Loading customer sentiment data...")
def load_sentiment_data():

    data = pd.read_csv(
        SENTIMENT_FILE,
        usecols=[
            "restaurant",
            "location",
            "predicted_sentiment"
        ],
        low_memory=False
    )

    for col in ["restaurant", "location"]:
        data[col] = (
            data[col].fillna("Unknown").astype(str).str.strip()
        )

    data["predicted_sentiment"] = (
        data["predicted_sentiment"]
        .fillna("Neutral")
        .astype(str)
        .str.strip()
        .str.title()
    )

    data = data[
        data["predicted_sentiment"].isin(SENTIMENTS)
            ].copy()

    data["restaurant_key"] = normalize_series(data["restaurant"])
    data["area_key"] = normalize_series(data["location"])

    return data


# =========================================================
# 3. LOAD MENU DATA
# =========================================================

@st.cache_data(show_spinner="Loading restaurant data...")
def load_swiggy_data():

    data = pd.read_csv(
        SWIGGY_FILE,
        usecols=[
            "restaurant",
            "location",
            "category",
            "dish",
            "price_inr",
            "rating",
            "rating_count"
        ],
        low_memory=False
    )

    for col in ["restaurant", "location", "category", "dish"]:
        data[col] = (
            data[col].fillna("").astype(str).str.strip()
        )

    for col in ["price_inr", "rating", "rating_count"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    data["restaurant_key"] = normalize_series(data["restaurant"])
    data["area_key"] = normalize_series(data["location"])

    return data


# =========================================================
# 4. LOAD EXTRACTED RESTAURANT DATA
# =========================================================

@st.cache_data(show_spinner="Loading cuisine and restaurant ratings...")
def load_extracted_data():

    data = pd.read_csv(
        EXTRACTED_FILE,
        usecols=[
            "restaurant_name",
            "location",
            "restaurant_rating",
            "cuisines",
            "review_rating"
        ],
        low_memory=False
    )

    data["restaurant_name"] = (
        data["restaurant_name"].fillna("").astype(str).str.strip()
    )

    data["location"] = (
        data["location"].fillna("").astype(str).str.strip()
    )

    data["cuisines"] = (
        data["cuisines"].fillna("").astype(str).str.strip()
    )

    data["restaurant_key"] = (
        data["restaurant_name"].apply(normalize_key)
    )

    data["area_key"] = normalize_series(data["location"])

    data["restaurant_rating_numeric"] = pd.to_numeric(
        data["restaurant_rating"]
        .astype(str)
        .str.extract(r"(\d+(?:\.\d+)?)")[0],
        errors="coerce"
    )

    data["review_rating_numeric"] = pd.to_numeric(
        data["review_rating"],
        errors="coerce"
    )

    return data


# =========================================================
# 5. LOAD ALL DATASETS
# =========================================================

try:
    zomato = load_sentiment_data()
    swiggy = load_swiggy_data()
    extracted = load_extracted_data()

except FileNotFoundError as error:
    st.error(
        f"File not found: {error.filename}. "
        "Keep all three CSV files in the same folder as app.py."
    )
    st.stop()

except Exception as error:
    st.error(f"Dataset loading error: {error}")
    st.stop()


# Cuisine matching is built once in cached lookup tables below.
# Avoid merging cuisine strings into every individual review row.

# =========================================================
# 7. SENTIMENT SUMMARY FUNCTION
# =========================================================

def sentiment_summary(data, group_columns):

    if data.empty:
        return pd.DataFrame(
            columns=group_columns + [
                "Positive",
                "Neutral",
                "Negative",
                "total_reviews",
                "positive_pct",
                "neutral_pct",
                "negative_pct",
                "sentiment_score"
            ]
        )

    grouped = (
        data.groupby(
            group_columns + ["predicted_sentiment"]
        )
        .size()
        .unstack(fill_value=0)
    )

    for sentiment in SENTIMENTS:
        if sentiment not in grouped.columns:
            grouped[sentiment] = 0

    grouped = grouped[SENTIMENTS].copy()

    grouped["total_reviews"] = grouped.sum(axis=1)

    grouped["positive_pct"] = (
        grouped["Positive"] / grouped["total_reviews"] * 100
    )

    grouped["neutral_pct"] = (
        grouped["Neutral"] / grouped["total_reviews"] * 100
    )

    grouped["negative_pct"] = (
        grouped["Negative"] / grouped["total_reviews"] * 100
    )

    grouped["sentiment_score"] = (
        (
            (grouped["Positive"] - grouped["Negative"])
            / grouped["total_reviews"] * 100
        ) + 100
    ) / 2

    grouped = grouped.reset_index()

    numeric_cols = [
        "Positive",
        "Neutral",
        "Negative",
        "total_reviews",
        "positive_pct",
        "neutral_pct",
        "negative_pct",
        "sentiment_score"
    ]

    for col in numeric_cols:
        grouped[col] = pd.to_numeric(
            grouped[col],
            errors="coerce"
        ).fillna(0)

    return grouped



# =========================================================
# CACHED LOOKUP TABLES / PRE-AGGREGATION FOR FAST FILTERING
# =========================================================

@st.cache_data(show_spinner="Preparing dashboard indexes...")
def build_dashboard_indexes():
    """
    Build expensive lookups once per app version/session cache.
    The dashboard filters these compact tables instead of repeatedly
    scanning and grouping the full review-level datasets.
    """
    sentiment_data = load_sentiment_data()
    extracted_data = load_extracted_data()
    swiggy_data = load_swiggy_data()

    # One row per restaurant + area with review counts by sentiment.
    sentiment_by_restaurant = sentiment_summary(
        sentiment_data,
        ["restaurant", "location"]
    )
    sentiment_by_restaurant["restaurant_key"] = normalize_series(
        sentiment_by_restaurant["restaurant"]
    )
    sentiment_by_restaurant["area_key"] = normalize_series(
        sentiment_by_restaurant["location"]
    )

    # Compact cuisine-to-restaurant/area mapping.
    cuisine_pairs = (
        extracted_data[["restaurant_key", "area_key", "cuisines"]]
        .dropna(subset=["cuisines"])
        .assign(cuisine=extracted_data["cuisines"].fillna("").str.split(","))
        .explode("cuisine")
    )
    cuisine_pairs["cuisine"] = cuisine_pairs["cuisine"].astype(str).str.strip()
    cuisine_pairs = cuisine_pairs[
        cuisine_pairs["cuisine"].ne("")
        & ~cuisine_pairs["cuisine"].str.lower().isin(["nan", "unknown"])
    ][["cuisine", "restaurant_key", "area_key"]].drop_duplicates()

    cuisine_options = sorted(cuisine_pairs["cuisine"].unique().tolist())

    # Restaurant selector options are also built once.
    restaurant_options = (
        sentiment_by_restaurant[
            ["restaurant", "location", "restaurant_key", "area_key"]
        ]
        .drop_duplicates()
        .sort_values(["restaurant", "location"])
        .reset_index(drop=True)
    )

    # Swiggy summary: calculate once, not on every Streamlit rerun.
    swiggy_summary_data = (
        swiggy_data.groupby(["restaurant_key", "area_key"])
        .agg(
            average_swiggy_rating=("rating", "mean"),
            swiggy_rating_count=("rating_count", "sum"),
            average_menu_price=("price_inr", "mean")
        )
        .reset_index()
    )

    # Restaurant ratings: aggregate the extracted data once.
    rating_source = extracted_data.dropna(
        subset=["restaurant_rating_numeric"]
    )
    restaurant_ratings_all = (
        rating_source.groupby(
            ["restaurant_name", "location", "restaurant_key", "area_key"]
        )
        .agg(
            average_rating=("restaurant_rating_numeric", "first"),
            rating_count=("review_rating_numeric", "count")
        )
        .reset_index()
    )

    return (
        sentiment_by_restaurant,
        cuisine_pairs,
        cuisine_options,
        restaurant_options,
        swiggy_summary_data,
        restaurant_ratings_all
    )


try:
    (
        sentiment_by_restaurant,
        cuisine_pairs,
        available_cuisines,
        restaurant_options,
        swiggy_summary,
        restaurant_ratings_all
    ) = build_dashboard_indexes()
except Exception as error:
    st.error(f"Dashboard preparation error: {error}")
    st.stop()


# =========================================================
# PREMIUM RESTAURANT CARD FUNCTION
# =========================================================

def render_restaurant_card(
    rank,
    name,
    location,
    score=None,
    reviews=None,
    positive_pct=None,
    rating=None,
    review_count=None,
    card_type="sentiment"
):
    safe_name = html.escape(str(name))
    safe_location = html.escape(str(location))

    if card_type == "sentiment":
        score_value = max(0.0, min(100.0, float(score or 0)))
        positive_value = max(0.0, min(100.0, float(positive_pct or 0)))
        st.markdown(
            f"""
            <div class="restaurant-card">
                <div class="restaurant-card-top">
                    <span class="restaurant-rank">#{rank} · TOP PICK</span>
                    <span class="restaurant-score">✦ {score_value:.1f}/100</span>
                </div>
                <div class="restaurant-name">{safe_name}</div>
                <div class="restaurant-location">📍 {safe_location}</div>
                <div class="restaurant-card-stats">
                    <span class="restaurant-chip">📝 {int(reviews or 0):,} reviews</span>
                    <span class="restaurant-chip positive">♥ {positive_value:.1f}% positive</span>
                </div>
                <div class="card-progress-label">
                    <span>POSITIVE FEEDBACK</span><span>{positive_value:.1f}%</span>
                </div>
                <div class="progress-track">
                    <div class="progress-fill" style="width:{positive_value:.1f}%"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        rating_value = max(0.0, min(5.0, float(rating or 0)))
        rating_width = rating_value / 5 * 100
        st.markdown(
            f"""
            <div class="restaurant-card">
                <div class="restaurant-card-top">
                    <span class="restaurant-rank">#{rank} · HIGHLY RATED</span>
                    <span class="restaurant-score">★ {rating_value:.2f}/5</span>
                </div>
                <div class="restaurant-name">{safe_name}</div>
                <div class="restaurant-location">📍 {safe_location}</div>
                <div class="restaurant-card-stats">
                    <span class="restaurant-chip rating">⭐ Customer rating</span>
                    <span class="restaurant-chip">📝 {int(review_count or 0):,} review records</span>
                </div>
                <div class="card-progress-label">
                    <span>RESTAURANT RATING</span><span>{rating_value:.2f}/5</span>
                </div>
                <div class="progress-track">
                    <div class="progress-fill" style="width:{rating_width:.1f}%"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# Restaurant/menu summary is prepared in build_dashboard_indexes().

# =========================================================
# 9. DASHBOARD HEADER
# =========================================================

st.markdown(
    """
    <div class="hero-wrap">
        <div class="hero-kicker">Bengaluru • Food • Community</div>
        <div class="hero-title">Find your next<br>favourite food spot.</div>
        <div class="hero-copy">
            Explore Bangalore's restaurant scene, discover cuisines
            and see what customers are saying — all in one place.
        </div>
        <div class="hero-pill">✦ Discover • Explore • Decide</div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 10. MAIN SEARCH SELECTION - LARGE CARDS
# =========================================================

st.markdown(
    """
    <h2 style="text-align:center; margin-bottom:5px;">
        🔍 How do you want to search?
    </h2>
    <p style="text-align:center; color:gray; font-size:16px;">
        Choose your preferred way to explore Bangalore restaurants.
    </p>
    """,
    unsafe_allow_html=True
)

search_options = {
    "📍 Area-based": "Explore restaurants by Bangalore location",
    "🍛 Cuisine-based": "Discover restaurants by your favourite food",
    "🏪 Restaurant-based": "Find and analyse a specific restaurant"
}

if "main_search_mode" not in st.session_state:
    st.session_state.main_search_mode = "📍 Area-based"

card1, card2, card3 = st.columns(3, gap="large")

cards = [
    (card1, "📍 Area-based", "Explore restaurants by Bangalore location"),
    (card2, "🍛 Cuisine-based", "Discover restaurants by your favourite food"),
    (card3, "🏪 Restaurant-based", "Find and analyse a specific restaurant")
]

for column, option, description in cards:

    with column:

        is_selected = (
            st.session_state.main_search_mode == option
        )

        border_color = "#16A36A" if is_selected else "#D9DDE5"
        background_color = "#EAF7F0" if is_selected else "transparent"

        st.markdown(
            f"""
            <div class="search-card {'selected' if is_selected else ''}">
                <div class="search-card-icon">{option.split()[0]}</div>
                <div class="search-card-title">{option.split(' ', 1)[1]}</div>
                <div class="search-card-copy">{description}</div>
                <div class="search-card-state">
                    {"✓ CURRENTLY SELECTED" if is_selected else "EXPLORE THIS OPTION"}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            "Selected ✓" if is_selected else "Choose",
            key=f"search_{option}",
            use_container_width=True,
            type="primary" if is_selected else "secondary"
        ):
            st.session_state.main_search_mode = option
            st.rerun()


search_mode = st.session_state.main_search_mode

st.divider()


# =========================================================
# 10A. APPLY THE SELECTED SEARCH FILTER
# =========================================================

search_ready = False
selected_summary = pd.DataFrame()
search_description = ""

selected_area = None
selected_cuisine = None
selected_restaurant = None
selected_restaurant_key = None
selected_area_key = None

if search_mode == "📍 Area-based":
    available_areas = sorted(
        area for area in sentiment_by_restaurant["location"].dropna().unique()
        if str(area).strip() and str(area).lower() != "unknown"
    )

    selected_area = st.selectbox(
        "📍 Choose a Bangalore area",
        options=available_areas,
        index=None,
        placeholder="Select an area..."
    )

    if selected_area:
        selected_area_key = normalize_key(selected_area)
        selected_summary = sentiment_by_restaurant[
            sentiment_by_restaurant["area_key"] == selected_area_key
        ].copy()
        search_description = (
            f"Showing restaurant sentiment for **{selected_area}**."
        )
        search_ready = not selected_summary.empty

elif search_mode == "🍛 Cuisine-based":

    selected_cuisine = st.selectbox(
        "🍛 Choose a cuisine",
        options=available_cuisines,
        index=None,
        placeholder="Select a cuisine..."
    )

    if selected_cuisine:
        cuisine_matches = cuisine_pairs[
            cuisine_pairs["cuisine"].str.casefold()
            == selected_cuisine.casefold()
        ][["restaurant_key", "area_key"]].drop_duplicates()

        selected_summary = sentiment_by_restaurant.merge(
            cuisine_matches,
            on=["restaurant_key", "area_key"],
            how="inner"
        )

        search_description = (
            f"Showing restaurant sentiment for the "
            f"**{selected_cuisine}** cuisine."
        )
        search_ready = not selected_summary.empty

elif search_mode == "🏪 Restaurant-based":

    restaurant_labels = {
        f"{row.restaurant} — {row.location}": (
            row.restaurant_key,
            row.area_key,
            row.restaurant,
            row.location
        )
        for row in restaurant_options.itertuples(index=False)
    }

    selected_restaurant_label = st.selectbox(
        "🏪 Choose a restaurant",
        options=list(restaurant_labels.keys()),
        index=None,
        placeholder="Search and select a restaurant..."
    )

    if selected_restaurant_label:
        (
            selected_restaurant_key,
            selected_area_key,
            selected_restaurant,
            selected_restaurant_area
        ) = restaurant_labels[selected_restaurant_label]

        selected_summary = sentiment_by_restaurant[
            (sentiment_by_restaurant["restaurant_key"] == selected_restaurant_key)
            & (sentiment_by_restaurant["area_key"] == selected_area_key)
        ].copy()

        selected_area = selected_restaurant_area
        search_description = (
            f"Showing customer sentiment for **{selected_restaurant}** "
            f"in **{selected_restaurant_area}**."
        )
        search_ready = not selected_summary.empty


if not search_ready:
    st.info(
        "👆 Choose an option above and make a selection to view "
        "the restaurant analysis and sentiment gauge."
    )
    st.stop()


# =========================================================
# 11. SHOW SELECTED RESULTS
# =========================================================

st.success(search_description)

# Merge only the compact restaurant-level summary, not the full review dataset.
selected_combined = selected_summary.merge(
    swiggy_summary,
    on=["restaurant_key", "area_key"],
    how="left"
)


# =========================================================
# 12. SENTIMENT GAUGE CALCULATIONS
# =========================================================

positive = int(selected_summary["Positive"].sum())
neutral = int(selected_summary["Neutral"].sum())
negative = int(selected_summary["Negative"].sum())

total = positive + neutral + negative

positive_pct = positive / total * 100 if total else 0
neutral_pct = neutral / total * 100 if total else 0
negative_pct = negative / total * 100 if total else 0

score = (
    ((positive - negative) / total * 100 + 100) / 2
    if total else 0
)

if score < 45:

    mood = "Negative"
    mood_color = "#DC6464"

    description = (
        "Customer feedback is mostly negative. "
        "Restaurants may need to improve customer experience."
    )

elif score < 55:

    mood = "Average"
    mood_color = "#E5AD35"

    description = (
        "Customer feedback is mixed. "
        "Customers have both positive and negative experiences."
    )

else:

    mood = "Positive"
    mood_color = "#16A36A"

    description = (
        "Customer feedback is mostly positive. "
        "Customers generally have a good experience."
    )


# Count restaurants with positive sentiment.

best_restaurants = selected_summary[
    selected_summary["sentiment_score"] >= 55
]

best_restaurant_count = len(best_restaurants)

total_restaurants = selected_summary[
    ["restaurant", "location"]
].drop_duplicates().shape[0]
# =========================================================
# 13. SENTIMENT GAUGE
# =========================================================

st.divider()

st.header("💗 Customer Sentiment Overview")

st.write(
    "The gauge represents the overall customer sentiment "
    "for your selected search."
)

st.subheader("📊 Your Search Results")

metric1, metric2, metric3 = st.columns(3)

metric1.metric(
    "🏬 Restaurants Found",
    f"{total_restaurants:,}"
)

metric2.metric(
    "🏆 Positive-Sentiment Restaurants",
    f"{best_restaurant_count:,}"
)

metric3.metric(
    "📝 Customer Reviews",
    f"{total:,}"
)


# Speedometer

gauge_col, guide_col = st.columns([1.55, 1])

with gauge_col:

    fig_gauge = go.Figure()

    gauge_ranges = [
        (0, 45, "#DC6464"),
        (45, 55, "#E5AD35"),
        (55, 100, "#16A36A")
    ]

    for start, end, color in gauge_ranges:

        start_angle = 180 - (start / 100) * 180
        end_angle = 180 - (end / 100) * 180

        angles = [
            math.radians(
                start_angle + (end_angle - start_angle) * i / 40
            )
            for i in range(41)
        ]

        x = [
            0.5 + 0.40 * math.cos(angle)
            for angle in angles
        ]

        y = [
            0.10 + 0.40 * math.sin(angle)
            for angle in angles
        ]

        fig_gauge.add_trace(
            go.Scatter(
                x=x,
                y=y,
                mode="lines",
                line=dict(color=color, width=25),
                hoverinfo="skip",
                showlegend=False
            )
        )

    # Moving needle position

    needle_angle = math.radians(
        180 - (score / 100) * 180
    )

    needle_x = 0.5 + 0.31 * math.cos(needle_angle)
    needle_y = 0.10 + 0.31 * math.sin(needle_angle)

    fig_gauge.add_trace(
        go.Scatter(
            x=[0.5, needle_x],
            y=[0.10, needle_y],
            mode="lines",
            line=dict(color="#222222", width=5),
            hoverinfo="skip",
            showlegend=False
        )
    )

    fig_gauge.add_trace(
        go.Scatter(
            x=[0.5],
            y=[0.10],
            mode="markers",
            marker=dict(
                size=17,
                color="#222222",
                line=dict(color="white", width=2)
            ),
            hoverinfo="skip",
            showlegend=False
        )
    )

    fig_gauge.add_annotation(
        x=0.5,
        y=0.30,
        text=f"<b>{score:.1f}</b>",
        showarrow=False,
        font=dict(size=36, color=mood_color)
    )

    fig_gauge.add_annotation(
        x=0.5,
        y=0.20,
        text=f"<b>{mood}</b>",
        showarrow=False,
        font=dict(size=19, color=mood_color)
    )

    for value in [0, 25, 45, 55, 75, 100]:

        angle = math.radians(180 - (value / 100) * 180)

        fig_gauge.add_annotation(
            x=0.5 + 0.47 * math.cos(angle),
            y=0.10 + 0.47 * math.sin(angle),
            text=str(value),
            showarrow=False,
            font=dict(size=11)
        )

    fig_gauge.update_layout(
        height=340,
        margin=dict(t=30, b=20, l=20, r=20),
        xaxis=dict(
            range=[-0.05, 1.05],
            visible=False,
            fixedrange=True
        ),
        yaxis=dict(
            range=[-0.05, 0.65],
            visible=False,
            fixedrange=True,
            scaleanchor="x",
            scaleratio=1
        ),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig_gauge,
        use_container_width=True,
        config={"displayModeBar": False}
    )


with guide_col:

    st.markdown("### 📖 Understanding the Score")

    st.markdown(
        """
        <div style="font-size:14px; line-height:1.5;">

        <div style="padding:12px; margin:8px 0;
        border-radius:8px; background:#FBE3E3; color:#7D2525;">
        <b>🔴 0–44 | Negative</b><br>
        More negative customer feedback.
        </div>

        <div style="padding:12px; margin:8px 0;
        border-radius:8px; background:#FFF2CC; color:#765600;">
        <b>🟡 45–54 | Average</b><br>
        Mixed customer experiences.
        </div>

        <div style="padding:12px; margin:8px 0;
        border-radius:8px; background:#DDF3E6; color:#185C37;">
                <b>🟢 55–100 | Positive</b><br>
        Mostly positive customer feedback.
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "The needle moves according to the sentiment "
        "score of your selected area, cuisine or restaurant."
    )

st.info(description)


# =========================================================
# 14. CUSTOMER REVIEW STATISTICS
# =========================================================

st.divider()

st.header("📊 Customer Review Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("📝 Total Reviews", f"{total:,}")
c2.metric("😍 Positive Reviews", f"{positive:,}", f"{positive_pct:.2f}%")
c3.metric("😐 Neutral Reviews", f"{neutral:,}", f"{neutral_pct:.2f}%")
c4.metric("😞 Negative Reviews", f"{negative:,}", f"{negative_pct:.2f}%")


sentiment_chart = pd.DataFrame({
    "Sentiment": SENTIMENTS,
    "Reviews": [positive, neutral, negative]
})

fig_sentiment = px.pie(
    sentiment_chart,
    names="Sentiment",
    values="Reviews",
    color="Sentiment",
    color_discrete_map=COLORS,
    hole=0.5
)

st.plotly_chart(
    fig_sentiment,
    use_container_width=True
)


# =========================================================
# 15. TOP 10 RESTAURANTS
# =========================================================

st.divider()

if search_mode == "🏪 Restaurant-based":

    st.header(f"🏪 {selected_restaurant}")

    row = selected_combined.iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Reviews",
        f"{int(row['total_reviews']):,}"
    )

    col2.metric(
        "Positive Feedback",
        f"{row['positive_pct']:.2f}%"
    )

    col3.metric(
        "Average Restaurant Rating",
        (
            f"{row['average_swiggy_rating']:.2f} / 5"
            if pd.notna(row["average_swiggy_rating"])
            else "Not available"
        )
    )

    sentiment_values = pd.DataFrame({
        "Sentiment": SENTIMENTS,
        "Reviews": [
            row["Positive"],
            row["Neutral"],
            row["Negative"]
        ]
    })

    fig_restaurant = px.bar(
        sentiment_values,
        x="Sentiment",
        y="Reviews",
        color="Sentiment",
        color_discrete_map=COLORS,
        title="Customer Sentiment"
    )

    st.plotly_chart(
        fig_restaurant,
        use_container_width=True
    )

else:

    st.header("🏆 Top 10 Restaurants")

    st.write(
        "The ten highest-ranked restaurants based on "
        "their customer sentiment scores."
    )

    top_restaurants = selected_summary.copy()

    top_restaurants["sentiment_score"] = pd.to_numeric(
        top_restaurants["sentiment_score"],
        errors="coerce"
    )

    top_restaurants = (
        top_restaurants[
            top_restaurants["total_reviews"] >= 500
        ]
        .dropna(subset=["sentiment_score"])
        .nlargest(10, "sentiment_score")
    )

    if not top_restaurants.empty:

        top_table = top_restaurants[
            [
                "restaurant",
                "location",
                "total_reviews",
                "positive_pct",
                "sentiment_score"
            ]
        ].rename(
            columns={
                "restaurant": "Restaurant",
                "location": "Area",
                "total_reviews": "Total Reviews",
                "positive_pct": "Positive Feedback (%)",
                "sentiment_score": "Sentiment Score"
            }
        )

        st.markdown(
            '<div class="table-intro">Discover the restaurants with the strongest customer sentiment.</div>',
            unsafe_allow_html=True
        )

        top_cards = top_restaurants.head(10).reset_index(drop=True)

        for row_start in range(0, len(top_cards), 2):
            card_cols = st.columns(2, gap="large")

            for offset, card_col in enumerate(card_cols):
                row_index = row_start + offset
                if row_index >= len(top_cards):
                    continue

                card_row = top_cards.iloc[row_index]
                with card_col:
                    render_restaurant_card(
                        rank=row_index + 1,
                        name=card_row["restaurant"],
                        location=card_row["location"],
                        score=card_row["sentiment_score"],
                        reviews=card_row["total_reviews"],
                        positive_pct=card_row["positive_pct"],
                        card_type="sentiment"
                    )

    else:

        st.info(
            "No restaurants have at least 500 reviews "
            "in this selection."
        )
        # =========================================================
# 16. AREA-BASED OVERALL RESTAURANT RATINGS
# =========================================================

st.divider()

st.header("📍 Area-Based Overall Restaurant Ratings")

st.write(
    "Restaurant ratings are based on extracted restaurant "
    "rating data. This section follows your current search selection."
)


# Filter the pre-aggregated restaurant rating table instead of rescanning
# the full extracted review dataset on every interaction.

if search_mode == "📍 Area-based":
    restaurant_ratings = restaurant_ratings_all[
        restaurant_ratings_all["area_key"] == normalize_key(selected_area)
    ].copy()

elif search_mode == "🍛 Cuisine-based":
    cuisine_keys = selected_summary[
        ["restaurant_key", "area_key"]
    ].drop_duplicates()

    restaurant_ratings = restaurant_ratings_all.merge(
        cuisine_keys,
        on=["restaurant_key", "area_key"],
        how="inner"
    )

else:
    restaurant_ratings = restaurant_ratings_all[
        (restaurant_ratings_all["restaurant_key"] == selected_restaurant_key)
        & (restaurant_ratings_all["area_key"] == selected_area_key)
    ].copy()


if not restaurant_ratings.empty:

    average_rating = restaurant_ratings["average_rating"].mean()

    restaurant_count = restaurant_ratings["restaurant_name"].nunique()

    rating_count = restaurant_ratings["rating_count"].sum()

    r1, r2, r3 = st.columns(3)

    r1.metric(
        "⭐ Overall Average Rating",
        f"{average_rating:.2f} / 5"
    )

    r2.metric(
        "🏬 Total Restaurants",
        f"{restaurant_count:,}"
    )

    r3.metric(
        "📝 Total Review Count",
        f"{rating_count:,}"
    )

    st.subheader("🏆 Highest Rated Restaurants")

    highest_rated = (
        restaurant_ratings
        .sort_values("average_rating", ascending=False)
        .rename(
            columns={
                "restaurant_name": "Restaurant",
                "location": "Area",
                "average_rating": "Average Rating (/5)",
                "rating_count": "Review Count"
            }
        )
    )

    highest_rated["Average Rating (/5)"] = (
        highest_rated["Average Rating (/5)"].round(2)
    )

    st.markdown(
        '<div class="table-intro">Explore the highest-rated restaurants in your current selection.</div>',
        unsafe_allow_html=True
    )

    highest_cards = highest_rated.head(10).reset_index(drop=True)

    for row_start in range(0, len(highest_cards), 2):
        card_cols = st.columns(2, gap="large")

        for offset, card_col in enumerate(card_cols):
            row_index = row_start + offset
            if row_index >= len(highest_cards):
                continue

            card_row = highest_cards.iloc[row_index]
            with card_col:
                render_restaurant_card(
                    rank=row_index + 1,
                    name=card_row["Restaurant"],
                    location=card_row["Area"],
                    rating=card_row["Average Rating (/5)"],
                    review_count=card_row["Review Count"],
                    card_type="rating"
                )

else:

    st.info(
        "No restaurant rating records are available "
        "for this selection."
    )


# =========================================================
# 17. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <h3>🍽️ Bangalore Restaurant Sentiment Analyzer</h3>
        <p>
            Powered by Natural Language Processing,
            TF-IDF and Logistic Regression.
        </p>
        <p>
            💗 Turning customer opinions into meaningful insights.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)