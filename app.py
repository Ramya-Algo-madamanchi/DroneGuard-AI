import streamlit as st
from pathlib import Path
from collections import Counter
from html import escape

from src.database import initialize_database, get_all_frames
from src.memory import initialize_memory, get_events, get_alerts
from src.video_tools import load_video_observations
from src.agent import DroneGuardAgent


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DroneGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent


# ==================================================
# 2. CUSTOM PREMIUM CSS
# ==================================================

st.html("""
<style>

.stApp {
    background: #0B1120;
    color: #E2E8F0;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #243044;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

h1, h2, h3 {
    letter-spacing: -0.7px;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Branding */

.brand {
    font-size: 25px;
    font-weight: 750;
    letter-spacing: -1px;
    color: #F8FAFC;
}

.brand-accent {
    color: #60A5FA;
}

.brand-subtitle {
    font-size: 12px;
    color: #94A3B8;
    margin-top: 5px;
}

.section-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.7px;
    color: #64748B;
    margin-top: 24px;
    margin-bottom: 10px;
}

/* Hero section */

.hero {
    background: linear-gradient(
        120deg,
        #14233D,
        #111827
    );
    border: 1px solid #2A3D59;
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 24px;
}

.hero-title {
    font-size: 32px;
    font-weight: 750;
    letter-spacing: -1.2px;
    color: #F8FAFC;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #94A3B8;
    font-size: 14px;
    line-height: 1.8;
}

.eyebrow {
    font-size: 11px;
    color: #60A5FA;
    letter-spacing: 2px;
    font-weight: 700;
    margin-bottom: 12px;
}

/* KPI cards */

.kpi-card {
    background: #151E2E;
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 22px;
    min-height: 150px;
    margin-bottom: 12px;
}

.kpi-label {
    color: #94A3B8;
    font-size: 13px;
    font-weight: 500;
}

.kpi-value {
    color: #F8FAFC;
    font-size: 38px;
    font-weight: 750;
    margin-top: 8px;
    letter-spacing: -1.5px;
}

.kpi-caption {
    color: #64748B;
    font-size: 12px;
    margin-top: 8px;
}

/* General cards */

.panel {
    background: #151E2E;
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 14px;
}

.panel-title {
    font-size: 17px;
    font-weight: 650;
    color: #F8FAFC;
    margin-bottom: 10px;
}

.muted {
    color: #94A3B8;
    font-size: 13px;
    line-height: 1.8;
}

/* Alert cards */

.alert-card {
    background: #151E2E;
    border: 1px solid #263449;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 16px;
}

.alert-high {
    border-left: 4px solid #F87171;
}

.alert-medium {
    border-left: 4px solid #FBBF24;
}

.alert-title {
    font-size: 19px;
    font-weight: 700;
    color: #F8FAFC;
}

.alert-meta {
    color: #94A3B8;
    font-size: 13px;
    margin-top: 10px;
    line-height: 1.8;
}

.alert-message {
    color: #E2E8F0;
    font-size: 14px;
    margin-top: 14px;
    margin-bottom: 14px;
}

.severity-high {
    background: #7F1D1D;
    color: #FCA5A5;
    padding: 5px 12px;
    border-radius: 7px;
    font-size: 11px;
    font-weight: 700;
}

.severity-medium {
    background: #78350F;
    color: #FCD34D;
    padding: 5px 12px;
    border-radius: 7px;
    font-size: 11px;
    font-weight: 700;
}

.evidence-tag {
    display: inline-block;
    background: #1E3A5F;
    color: #93C5FD;
    border-radius: 6px;
    padding: 5px 10px;
    font-size: 12px;
    margin: 3px;
}

/* Event cards */

.event-card {
    background: #151E2E;
    border: 1px solid #263449;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 12px;
}

.event-title {
    color: #F1F5F9;
    font-size: 16px;
    font-weight: 650;
}

.event-time {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 8px;
}

/* AI Assistant */

.chat-welcome {
    text-align: center;
    padding: 35px 15px 20px;
}

.chat-logo {
    font-size: 48px;
    margin-bottom: 16px;
}

.chat-title {
    font-size: 34px;
    font-weight: 750;
    letter-spacing: -1.4px;
    color: #F8FAFC;
}

.chat-subtitle {
    font-size: 15px;
    color: #94A3B8;
    line-height: 1.8;
    max-width: 650px;
    margin: 12px auto;
}

[data-testid="stChatMessage"] {
    background: #111B2B;
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 18px;
}

.stButton > button {
    background: #172337;
    border: 1px solid #30435E;
    border-radius: 12px;
    color: #E2E8F0;
    min-height: 48px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #203550;
    border-color: #60A5FA;
    color: #FFFFFF;
}

/* Status */

.status-box {
    background: #10271F;
    border: 1px solid #214D3B;
    color: #86EFAC;
    border-radius: 10px;
    padding: 12px;
    font-size: 12px;
    margin-top: 20px;
}

.disclaimer {
    color: #64748B;
    font-size: 11px;
    text-align: center;
    margin-top: 20px;
    line-height: 1.8;
}

</style>
""")


# ==================================================
# 3. INITIALIZE DATA
# ==================================================

initialize_database()
initialize_memory()

frames = get_all_frames()
events = get_events()
alerts = get_alerts()
video_observations = load_video_observations()

truck_entries = [
    event for event in events
    if event["object_type"] == "truck"
    and event["activity"] == "entering"
]

high_alerts = [
    alert for alert in alerts
    if alert["severity"] == "HIGH"
]

medium_alerts = [
    alert for alert in alerts
    if alert["severity"] == "MEDIUM"
]


# ==================================================
# 4. SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = DroneGuardAgent()


# ==================================================
# 5. REUSABLE UI COMPONENTS
# ==================================================

def safe(value):
    return escape(str(value))


def hero(label, title, subtitle):

    st.html(f"""
    <div class="hero">
        <div class="eyebrow">{safe(label)}</div>
        <div class="hero-title">{safe(title)}</div>
        <div class="hero-subtitle">
            {safe(subtitle)}
        </div>
    </div>
    """)


def kpi_card(label, value, caption, color="#60A5FA"):

    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-label">{safe(label)}</div>
        <div class="kpi-value" style="color:{color}">
            {safe(value)}
        </div>
        <div class="kpi-caption">
            {safe(caption)}
        </div>
    </div>
    """)


def alert_card(alert):

    severity = alert["severity"]

    css_class = (
        "high" if severity == "HIGH"
        else "medium"
    )

    title = alert["alert_type"].replace(
        "_", " "
    ).title()

    evidence = " ".join(
        f'<span class="evidence-tag">'
        f'Frame {safe(frame_id)}</span>'
        for frame_id in alert["frame_ids"]
    )

    st.html(f"""
    <div class="alert-card alert-{css_class}">

        <span class="severity-{css_class}">
            {safe(severity)} PRIORITY
        </span>

        <div class="alert-title"
             style="margin-top:14px;">
            {safe(title)}
        </div>

        <div class="alert-meta">
            Location: {safe(alert["location"])}
            <br>
            Timestamp: {safe(alert["timestamp"])}
        </div>

        <div class="alert-message">
            {safe(alert["message"])}
        </div>

        <div class="muted">
            Supporting evidence
        </div>

        {evidence}

        <div class="alert-meta"
             style="margin-top:16px;">
            Recommended action:
            {safe(alert["recommendation"])}
        </div>

    </div>
    """)


def event_card(event):

    title = " ".join(
        str(value)
        for value in [
            event.get("color"),
            event.get("model") or event.get("object_type"),
            event.get("activity")
        ]
        if value
    ).title()

    evidence = " ".join(
        f'<span class="evidence-tag">'
        f'Frame {safe(frame_id)}</span>'
        for frame_id in event["frame_ids"]
    )

    st.html(f"""
    <div class="event-card">

        <div class="event-title">
            {safe(title)}
        </div>

        <div class="event-time">
            {safe(event["location"])}
            <br>
            First seen: {safe(event["first_seen"])}
            <br>
            Last seen: {safe(event["last_seen"])}
        </div>

        <div style="margin-top:12px;">
            {evidence}
        </div>

    </div>
    """)


# ==================================================
# 6. SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.html("""
    <div class="brand">
        🛡️ Drone<span class="brand-accent">Guard</span>
    </div>
    <div class="brand-subtitle">
        SECURITY INTELLIGENCE PLATFORM
    </div>
    """)

    st.html("""
    <div class="section-label">WORKSPACE</div>
    """)

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Security Alerts",
            "Event History",
            "Video Analysis",
            "AI Assistant"
        ],
        format_func=lambda value: {
            "Overview": "◈  Overview",
            "Security Alerts": "◉  Security Alerts",
            "Event History": "▤  Event History",
            "Video Analysis": "▷  Video Analysis",
            "AI Assistant": "✦  AI Assistant"
        }[value],
        label_visibility="collapsed"
    )

    st.divider()

    st.html("""
    <div class="section-label">SYSTEM INFORMATION</div>
    """)

    st.caption("Language model")
    st.markdown("**Qwen3:1.7B**")

    st.caption("Vision model")
    st.markdown("**BLIP Base**")

    st.caption("Execution environment")
    st.markdown("**Local · CPU inference**")

    st.html("""
    <div class="status-box">
        ● Local dashboard initialized
    </div>
    """)

    st.caption("DroneGuard AI · Prototype v1.0")


# ==================================================
# 7. OVERVIEW DASHBOARD
# ==================================================

if page == "Overview":

    hero(
        "MONITORING WORKSPACE",
        "Security Intelligence Overview",
        "Monitor drone observations, investigate "
        "potential incidents and explore contextual "
        "security insights."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        kpi_card(
            "Indexed Frames",
            len(frames),
            "Simulated observations"
        )

    with col2:
        kpi_card(
            "Distinct Events",
            len(events),
            "Context-aware grouping",
            "#A78BFA"
        )

    with col3:
        kpi_card(
            "Security Alerts",
            len(alerts),
            "Requires human review",
            "#F87171"
        )

    with col4:
        kpi_card(
            "Video Observations",
            len(video_observations),
            "AI-generated captions",
            "#34D399"
        )

    st.markdown("### Monitoring analytics")

    left, right = st.columns([1.2, 1])

    with left:

        with st.container(border=True):

            st.markdown("**Object distribution**")

            st.caption(
                "Object categories in simulated frames"
            )

            distribution = Counter(
                frame["object_type"]
                for frame in frames
            )

            total = len(frames)

            if not distribution:
                st.info("No indexed frames available.")

            for object_type, count in (
                distribution.most_common()
            ):

                label_col, value_col = st.columns([3, 1])

                with label_col:
                    st.markdown(
                        f"**{object_type.title()}**"
                    )

                with value_col:
                    st.markdown(f"**{count}**")

                st.progress(
                    count / total if total else 0
                )

    with right:

        with st.container(border=True):

            st.markdown("**Operational summary**")

            st.caption("Simulated monitoring session")

            st.metric(
                "Distinct truck entries",
                len(truck_entries)
            )

            a, b = st.columns(2)

            with a:
                st.metric(
                    "High priority",
                    len(high_alerts)
                )

            with b:
                st.metric(
                    "Medium priority",
                    len(medium_alerts)
                )

            st.caption(
                "Repeated observations are grouped "
                "using temporal context."
            )

    st.markdown("### Recent security incidents")

    if not alerts:
        st.info("No security alerts recorded.")

    for alert in alerts[-3:]:
        alert_card(alert)


# ==================================================
# 8. SECURITY ALERTS
# ==================================================

elif page == "Security Alerts":

    hero(
        "INCIDENT MANAGEMENT",
        "Security Alerts",
        "Review potential incidents, supporting "
        "evidence and recommended human actions."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        kpi_card(
            "Total Alerts",
            len(alerts),
            "Recorded incidents"
        )

    with col2:
        kpi_card(
            "High Priority",
            len(high_alerts),
            "Possible safety incidents",
            "#F87171"
        )

    with col3:
        kpi_card(
            "Medium Priority",
            len(medium_alerts),
            "Requires investigation",
            "#FBBF24"
        )

    severity_filter = st.selectbox(
        "Filter by severity",
        ["All", "HIGH", "MEDIUM"]
    )

    filtered_alerts = [
        alert for alert in alerts
        if severity_filter == "All"
        or alert["severity"] == severity_filter
    ]

    st.caption(
        f"Showing {len(filtered_alerts)} alerts"
    )

    if not filtered_alerts:
        st.info("No matching alerts.")

    for alert in filtered_alerts:
        alert_card(alert)

    st.info(
        "Alerts originate from simulated observations "
        "and represent possible incidents, "
        "not confirmed threats."
    )


# ==================================================
# 9. EVENT HISTORY
# ==================================================

elif page == "Event History":

    hero(
        "CONTEXTUAL MEMORY",
        "Event History",
        "Explore distinct activities and trace them "
        "back to timestamped frame observations."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        kpi_card(
            "Total Events",
            len(events),
            "Stored contextual events"
        )

    with col2:
        kpi_card(
            "Indexed Frames",
            len(frames),
            "Supporting observations"
        )

    with col3:
        kpi_card(
            "Truck Entries",
            len(truck_entries),
            "Distinct entry events",
            "#34D399"
        )

    event_tab, frame_tab = st.tabs([
        "Distinct Events",
        "Indexed Frames"
    ])

    with event_tab:

        categories = ["All"] + sorted({
            event["object_type"]
            for event in events
        })

        selected_object = st.selectbox(
            "Filter by object type",
            categories
        )

        filtered_events = [
            event for event in events
            if selected_object == "All"
            or event["object_type"] == selected_object
        ]

        st.caption(
            f"{len(filtered_events)} matching events"
        )

        if not filtered_events:
            st.info("No matching events.")

        for event in filtered_events:
            event_card(event)

    with frame_tab:

        for frame in frames:

            with st.expander(
                f"Frame {frame['frame_id']} · "
                f"{frame['location']} · "
                f"{frame['object_type'].title()}"
            ):

                st.markdown(
                    f"**Timestamp:** {frame['timestamp']}"
                )

                st.markdown(
                    f"**Altitude:** {frame['altitude_m']} m"
                )

                st.markdown(
                    f"**Activity:** {frame['activity']}"
                )

                st.markdown(
                    f"**Description:** {frame['description']}"
                )


# ==================================================
# 10. VIDEO ANALYSIS
# ==================================================

elif page == "Video Analysis":

    hero(
        "VISION INTELLIGENCE",
        "Video Analysis",
        "Explore sampled video frames and retrieve "
        "timestamped AI-generated visual descriptions."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        kpi_card(
            "Captioned Frames",
            len(video_observations),
            "Stored visual observations"
        )

    with col2:
        kpi_card(
            "Vision Model",
            "BLIP",
            "Image caption generation",
            "#A78BFA"
        )

    with col3:
        kpi_card(
            "Sampling",
            "2 sec",
            "Configured demo interval",
            "#34D399"
        )

    video_col, insight_col = st.columns([1.4, 1])

    with video_col:

        st.markdown("### Source footage")

        video_path = BASE_DIR / "data" / "sample.mp4"

        if video_path.exists():

            st.video(str(video_path))

        else:

            st.warning(
                "Video file not found. Place a video "
                "at data/sample.mp4."
            )

    with insight_col:

        with st.container(border=True):

            st.markdown("### Analysis information")

            st.markdown(
                "**Processing:** Offline frame sampling"
            )

            st.markdown(
                "**Inference:** Local CPU"
            )

            st.markdown(
                "**Output:** Timestamped captions"
            )

            st.markdown(
                "**Source:** Actual video footage"
            )

            st.caption(
                "AI-generated captions may contain "
                "inaccurate descriptions."
            )

    st.markdown("### Search visual observations")

    keyword = st.text_input(
        "Search captions",
        placeholder="Search for person, car, bike..."
    )

    filtered_observations = [
        observation
        for observation in video_observations
        if keyword.lower().strip()
        in observation["description"].lower()
    ]

    st.caption(
        f"{len(filtered_observations)} matching observations"
    )

    if not filtered_observations:
        st.info("No matching sampled captions.")

    for observation in filtered_observations:

        st.html(f"""
        <div class="event-card">

            <div class="event-title">
                {safe(observation["timestamp_seconds"])}
                seconds
            </div>

            <div class="event-time">
                Frame {safe(observation["frame_id"])}
                · BLIP-generated caption
            </div>

            <div class="alert-message">
                {safe(observation["description"])}
            </div>

        </div>
        """)


# ==================================================
# 11. AI ASSISTANT
# ==================================================

elif page == "AI Assistant":

    top_left, top_right = st.columns([4, 1])

    with top_left:

        st.markdown("### ✦ DroneGuard Assistant")

        st.caption(
            "Hybrid retrieval · Local AI · Evidence-based"
        )

    with top_right:

        if st.button(
            "＋ New chat",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.session_state.agent = DroneGuardAgent()

            st.rerun()

    st.divider()

    selected_prompt = None

    # Welcome screen

    if not st.session_state.messages:

        st.html("""
        <div class="chat-welcome">

            <div class="chat-logo">✦</div>

            <div class="chat-title">
                Your AI security analyst
            </div>

            <div class="chat-subtitle">
                Explore drone observations, investigate
                security alerts and discover insights
                from your monitoring data.
            </div>

        </div>
        """)

        st.markdown("##### Suggested investigations")

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "🚚  Track blue truck entries",
                use_container_width=True
            ):
                selected_prompt = (
                    "How many times did the blue truck enter?"
                )

            if st.button(
                "🛡️  Investigate security alerts",
                use_container_width=True
            ):
                selected_prompt = (
                    "Show me all security alerts."
                )

        with col2:

            if st.button(
                "🎥  Summarize video footage",
                use_container_width=True
            ):
                selected_prompt = (
                    "Summarize the actual video in one sentence."
                )

            if st.button(
                "🔍  Find loitering evidence",
                use_container_width=True
            ):
                selected_prompt = (
                    "Which frames support the loitering alert?"
                )

    # Display previous messages

    for message in st.session_state.messages:

        avatar = (
            "👤" if message["role"] == "user"
            else "🛡️"
        )

        with st.chat_message(
            message["role"],
            avatar=avatar
        ):

            st.markdown(message["content"])

    # Chat input

    typed_prompt = st.chat_input(
        "Ask anything about your monitoring data..."
    )

    question = typed_prompt or selected_prompt

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message(
            "user",
            avatar="👤"
        ):

            st.markdown(question)

        with st.chat_message(
            "assistant",
            avatar="🛡️"
        ):

            with st.spinner(
                "Retrieving supporting evidence..."
            ):

                try:

                    answer = (
                        st.session_state.agent.ask(question)
                    )

                except Exception as error:

                    answer = (
                        "The assistant could not complete "
                        f"the request: {error}"
                    )

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    st.html("""
    <div class="disclaimer">
        DroneGuard AI can make mistakes.
        Verify generated insights and security alerts
        against supporting evidence.
    </div>
    """)