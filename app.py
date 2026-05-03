from __future__ import annotations

import json
import os
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd
import streamlit as st


APP_DIR = Path(__file__).parent
DATA_PATH = APP_DIR / "nook_data.json"

STACK = [
    {
        "need": "Actual database",
        "tool": "Supabase",
        "why": "Free PostgreSQL, table editor, backups, row level security.",
        "env": "SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY",
        "status": "ready to connect",
    },
    {
        "need": "Real auth",
        "tool": "Supabase Auth",
        "why": "Email/password, magic links, roles, and policies in the same project.",
        "env": "SUPABASE_ANON_KEY",
        "status": "ready to connect",
    },
    {
        "need": "Backend API",
        "tool": "FastAPI or Node.js/Express",
        "why": "Keeps secrets out of the frontend and handles payments, webhooks, and AI routes.",
        "env": "API_BASE_URL",
        "status": "planned",
    },
    {
        "need": "Payments",
        "tool": "Razorpay India",
        "why": "UPI, cards, payment links, invoices, and India-friendly checkout.",
        "env": "RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET",
        "status": "ready to connect",
    },
    {
        "need": "Email",
        "tool": "Resend or Brevo",
        "why": "Transactional email for approvals, reminders, receipts, and newsletters.",
        "env": "RESEND_API_KEY or BREVO_API_KEY",
        "status": "ready to connect",
    },
    {
        "need": "Hosting",
        "tool": "Vercel",
        "why": "Free frontend hosting, previews, env vars, and serverless routes.",
        "env": "VERCEL_PROJECT_ID",
        "status": "planned",
    },
    {
        "need": "Frontend framework",
        "tool": "Next.js + React + Tailwind",
        "why": "Best production frontend path after this Streamlit prototype proves the workflow.",
        "env": "NEXT_PUBLIC_API_BASE_URL",
        "status": "future frontend",
    },
    {
        "need": "AI features",
        "tool": "Groq free API",
        "why": "Fast low-cost classification, invite matching, and message drafting.",
        "env": "GROQ_API_KEY",
        "status": "ready to connect",
    },
]

TIER_ORDER = ["first out", "in between plans", "worth it", "you had to be there"]
PRESENCE_TAGS = ["quiet energy", "open to new", "observing", "expressive", "needs easing"]
STATUS_OPTIONS = ["pending", "waitlist", "approved", "declined"]


def sample_data() -> dict:
    today = date.today()
    members = [
        {
            "id": "m001",
            "name": "Aarav Mehta",
            "email": "aarav@example.com",
            "status": "approved",
            "sessions": 5,
            "tier": "worth it",
            "presence_tag": "open to new",
            "comfort_level": 4,
            "newsletter": "yes",
            "budget": "₹700-₹1,500",
            "availability": "weekday evenings",
            "intent": "Wants a softer social life outside work circles.",
            "ready_for_invite": True,
            "joined": str(today - timedelta(days=64)),
        },
        {
            "id": "m002",
            "name": "Mira Iyer",
            "email": "mira@example.com",
            "status": "pending",
            "sessions": 0,
            "tier": "first out",
            "presence_tag": "quiet energy",
            "comfort_level": 2,
            "newsletter": "no",
            "budget": "₹500-₹900",
            "availability": "weekends",
            "intent": "New in the city and looking for low-pressure rooms.",
            "ready_for_invite": False,
            "joined": str(today - timedelta(days=3)),
        },
        {
            "id": "m003",
            "name": "Kabir Rao",
            "email": "kabir@example.com",
            "status": "approved",
            "sessions": 2,
            "tier": "in between plans",
            "presence_tag": "observing",
            "comfort_level": 3,
            "newsletter": "yes",
            "budget": "₹900-₹1,800",
            "availability": "friday nights",
            "intent": "Likes intimate creative rooms and reflective conversations.",
            "ready_for_invite": True,
            "joined": str(today - timedelta(days=28)),
        },
        {
            "id": "m004",
            "name": "Naina Kapoor",
            "email": "naina@example.com",
            "status": "waitlist",
            "sessions": 0,
            "tier": "first out",
            "presence_tag": "needs easing",
            "comfort_level": 1,
            "newsletter": "no",
            "budget": "₹500-₹700",
            "availability": "sundays",
            "intent": "Interested, but anxious about walking into new rooms.",
            "ready_for_invite": False,
            "joined": str(today - timedelta(days=7)),
        },
        {
            "id": "m005",
            "name": "Rhea Sen",
            "email": "rhea@example.com",
            "status": "approved",
            "sessions": 7,
            "tier": "you had to be there",
            "presence_tag": "expressive",
            "comfort_level": 5,
            "newsletter": "yes",
            "budget": "₹1,500-₹2,500",
            "availability": "late evenings",
            "intent": "Brings people together but wants to be hosted sometimes.",
            "ready_for_invite": True,
            "joined": str(today - timedelta(days=94)),
        },
    ]
    facilitators = [
        {
            "id": "f001",
            "uid": "riya.fac",
            "name": "Riya Kapoor",
            "email": "riya@example.com",
            "status": "holding",
            "access": "worth it",
            "style": "calm",
            "sessions_run": 12,
            "refs": 4,
            "notes": "Most requested facilitator. Excellent with quiet rooms.",
        },
        {
            "id": "f002",
            "uid": "aryan.fac",
            "name": "Aryan Sharma",
            "email": "aryan@example.com",
            "status": "holding",
            "access": "worth it",
            "style": "energetic",
            "sessions_run": 8,
            "refs": 3,
            "notes": "Strong at bridging activity into conversation.",
        },
        {
            "id": "f003",
            "uid": "sneha.fac",
            "name": "Sneha Verma",
            "email": "sneha@example.com",
            "status": "noticing",
            "access": "in between plans",
            "style": "calm",
            "sessions_run": 4,
            "refs": 2,
            "notes": "Candidate facilitator, good emotional read of the room.",
        },
    ]
    experiences = [
        {
            "id": "e001",
            "name": "Soft Friday",
            "date": str(today + timedelta(days=5)),
            "venue": "Bhopal Bytes Cafe",
            "tier": "worth it",
            "vibe": "low pressure",
            "capacity": 8,
            "price": 999,
            "facilitator": "Riya Kapoor",
            "invited": ["Aarav Mehta", "Kabir Rao", "Rhea Sen"],
            "confirmed": ["Aarav Mehta", "Rhea Sen"],
            "act1": "Arrive slow, table prompts, no forced introductions.",
            "act2": "Tiny collaborative playlist build.",
            "act3": "Dessert and two-person reflection cards.",
        },
        {
            "id": "e002",
            "name": "After Work Unwind",
            "date": str(today + timedelta(days=12)),
            "venue": "Courtyard Studio",
            "tier": "in between plans",
            "vibe": "creative",
            "capacity": 10,
            "price": 799,
            "facilitator": "Aryan Sharma",
            "invited": ["Kabir Rao"],
            "confirmed": [],
            "act1": "Tea and object-based icebreaker.",
            "act2": "Shared zine page.",
            "act3": "Open table, no performance.",
        },
    ]
    payments = [
        {
            "id": "p001",
            "member": "Aarav Mehta",
            "evening": "Soft Friday",
            "amount": 999,
            "method": "razorpay",
            "status": "paid",
            "date": str(today - timedelta(days=1)),
        },
        {
            "id": "p002",
            "member": "Rhea Sen",
            "evening": "Soft Friday",
            "amount": 999,
            "method": "upi",
            "status": "pending",
            "date": str(today),
        },
    ]
    return {"members": members, "facilitators": facilitators, "experiences": experiences, "payments": payments}


def load_data() -> dict:
    if DATA_PATH.exists():
        return json.loads(DATA_PATH.read_text(encoding="utf-8"))
    data = sample_data()
    save_data(data)
    return data


def save_data(data: dict) -> None:
    DATA_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")


def require_state() -> None:
    if "data" not in st.session_state:
        st.session_state.data = load_data()
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False


def money(value: int | float) -> str:
    return f"₹{int(value):,}"


def df_for(key: str) -> pd.DataFrame:
    return pd.DataFrame(st.session_state.data.get(key, []))


def persist_editor(key: str, edited_df: pd.DataFrame) -> None:
    st.session_state.data[key] = edited_df.fillna("").to_dict("records")
    save_data(st.session_state.data)


def env_state(env_names: str) -> str:
    names = [name.strip() for part in env_names.split(" or ") for name in part.split(",")]
    found = [name for name in names if name and os.getenv(name)]
    return "configured" if found else "missing"


def apply_theme() -> None:
    st.set_page_config(page_title="nook control room", page_icon="N", layout="wide")
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Syne:wght@400;600;700;800&display=swap');
        :root {
          --bg: #0a0a0a;
          --surface: #111111;
          --surface2: #171717;
          --border: #262626;
          --orange: #e05c1a;
          --text: #f4f4f5;
          --muted: #a1a1aa;
        }
        .stApp { background: var(--bg); color: var(--text); }
        h1, h2, h3 { font-family: 'Bebas Neue', sans-serif; letter-spacing: 0.04em; }
        h1 { color: var(--orange); font-size: 4rem; }
        .block-container { padding-top: 2rem; }
        [data-testid="stMetric"] {
          background: var(--surface);
          border: 1px solid var(--border);
          border-left: 3px solid var(--orange);
          border-radius: 8px;
          padding: 1rem;
        }
        [data-testid="stSidebar"] { background: var(--surface); border-right: 1px solid var(--border); }
        .nook-card {
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: 8px;
          padding: 1rem;
          margin-bottom: .75rem;
        }
        .stack-chip {
          display: inline-block;
          border: 1px solid rgba(224, 92, 26, .35);
          color: #ffb088;
          background: rgba(224, 92, 26, .12);
          border-radius: 999px;
          padding: .2rem .65rem;
          margin: .15rem .25rem .15rem 0;
          font-size: .82rem;
        }
        .small-muted { color: var(--muted); font-size: .9rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def login() -> None:
    st.markdown("# NOOK")
    st.caption("control room · Streamlit prototype")
    with st.form("login"):
        user = st.text_input("username", value="admin")
        password = st.text_input("password", type="password", value="nook")
        submitted = st.form_submit_button("enter")
    if submitted:
        if user.strip() and password.strip():
            st.session_state.logged_in = True
            st.session_state.user = user
            st.rerun()
        st.error("Enter any username and password for the local prototype.")
    st.info("Prototype login only. Production auth should move to Supabase Auth.")


def sidebar() -> str:
    st.sidebar.markdown("## NOOK")
    st.sidebar.caption("control room")
    page = st.sidebar.radio(
        "Navigate",
        [
            "Dashboard",
            "Real Tool Stack",
            "Members",
            "Experiences",
            "Facilitators",
            "Payments",
            "AI Room",
            "Settings",
        ],
    )
    st.sidebar.divider()
    st.sidebar.caption(f"signed in as {st.session_state.get('user', 'admin')}")
    if st.sidebar.button("logout"):
        st.session_state.logged_in = False
        st.rerun()
    return page


def dashboard() -> None:
    data = st.session_state.data
    members = data["members"]
    experiences = data["experiences"]
    payments = data["payments"]
    approved = [m for m in members if m["status"] == "approved"]
    pending = [m for m in members if m["status"] in {"pending", "waitlist"}]
    paid_total = sum(p["amount"] for p in payments if p["status"] == "paid")
    newsletter_mrr = len([m for m in approved if m.get("newsletter") == "yes"]) * 99

    st.markdown("# NOOK")
    st.caption("member flow, facilitator flow, payments, and stack readiness in one Streamlit control room")
    cols = st.columns(5)
    cols[0].metric("approved", len(approved))
    cols[1].metric("incoming", len(pending))
    cols[2].metric("evenings", len(experiences))
    cols[3].metric("paid revenue", money(paid_total))
    cols[4].metric("newsletter MRR", money(newsletter_mrr))

    st.subheader("Incoming attention")
    incoming = pd.DataFrame(pending)
    if incoming.empty:
        st.success("No pending applications.")
    else:
        st.dataframe(incoming[["name", "status", "presence_tag", "comfort_level", "availability", "intent"]], use_container_width=True)

    st.subheader("Upcoming evenings")
    exp_df = df_for("experiences")
    if not exp_df.empty:
        st.dataframe(exp_df[["name", "date", "venue", "tier", "capacity", "price", "facilitator"]], use_container_width=True)


def stack_page() -> None:
    st.markdown("# REAL TOOL STACK")
    st.caption("The production checklist you asked for, mapped to this app.")
    rows = []
    for item in STACK:
        rows.append({**item, "env_state": env_state(item["env"])})
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    st.subheader("Connection plan")
    st.markdown(
        """
        <span class="stack-chip">Supabase PostgreSQL</span>
        <span class="stack-chip">Supabase Auth</span>
        <span class="stack-chip">FastAPI / Express</span>
        <span class="stack-chip">Razorpay</span>
        <span class="stack-chip">Resend / Brevo</span>
        <span class="stack-chip">Vercel</span>
        <span class="stack-chip">Next.js + React + Tailwind</span>
        <span class="stack-chip">Groq</span>
        """,
        unsafe_allow_html=True,
    )
    st.write(
        "This Streamlit app is the runnable prototype. For production, keep Streamlit as an internal ops console or migrate the member-facing frontend to Next.js while the API owns Supabase, Razorpay, email, and Groq secrets."
    )
    with st.expander("Suggested database tables"):
        st.code(
            """members(id, name, email, status, tier, presence_tag, comfort_level, newsletter, ready_for_invite)
facilitators(id, uid, name, email, status, access, style, sessions_run, notes)
experiences(id, name, date, venue, tier, vibe, capacity, price, facilitator_id)
experience_invites(id, experience_id, member_id, status)
payments(id, member_id, experience_id, amount, method, razorpay_payment_id, status, date)
messages(id, from_user_id, to_user_id, subject, body, type, read, created_at)""",
            language="sql",
        )


def members_page() -> None:
    st.markdown("# MEMBERS")
    status_filter = st.multiselect("status", STATUS_OPTIONS, default=STATUS_OPTIONS)
    df = df_for("members")
    if status_filter and not df.empty:
        df = df[df["status"].isin(status_filter)]
    edited = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "status": st.column_config.SelectboxColumn(options=STATUS_OPTIONS),
            "tier": st.column_config.SelectboxColumn(options=TIER_ORDER),
            "presence_tag": st.column_config.SelectboxColumn(options=PRESENCE_TAGS),
            "ready_for_invite": st.column_config.CheckboxColumn(),
        },
    )
    if st.button("Save member changes"):
        full = df_for("members")
        edited_ids = set(edited["id"].tolist()) if "id" in edited else set()
        remaining = full[~full["id"].isin(edited_ids)] if "id" in full else pd.DataFrame()
        persist_editor("members", pd.concat([remaining, edited], ignore_index=True))
        st.success("Members saved.")

    st.subheader("Add application")
    with st.form("add_member"):
        c1, c2, c3 = st.columns(3)
        name = c1.text_input("name")
        email = c2.text_input("email")
        presence = c3.selectbox("presence", PRESENCE_TAGS)
        intent = st.text_area("intent")
        submitted = st.form_submit_button("Add as pending")
    if submitted and name:
        data = st.session_state.data
        data["members"].append(
            {
                "id": f"m{int(datetime.now().timestamp())}",
                "name": name,
                "email": email,
                "status": "pending",
                "sessions": 0,
                "tier": "first out",
                "presence_tag": presence,
                "comfort_level": 2,
                "newsletter": "no",
                "budget": "",
                "availability": "",
                "intent": intent,
                "ready_for_invite": False,
                "joined": str(date.today()),
            }
        )
        save_data(data)
        st.success("Application added.")
        st.rerun()


def experiences_page() -> None:
    st.markdown("# EXPERIENCES")
    df = df_for("experiences")
    edited = st.data_editor(df, use_container_width=True, num_rows="dynamic")
    if st.button("Save experiences"):
        persist_editor("experiences", edited)
        st.success("Experiences saved.")

    st.subheader("Quick build")
    with st.form("quick_build"):
        c1, c2, c3 = st.columns(3)
        name = c1.text_input("name", "New Friday Room")
        event_date = c2.date_input("date", date.today() + timedelta(days=10))
        price = c3.number_input("price", min_value=0, value=999, step=100)
        venue = st.text_input("venue", "Cafe TBD")
        vibe = st.selectbox("vibe", ["low pressure", "creative", "reflective", "energetic"])
        facilitator = st.selectbox("facilitator", [f["name"] for f in st.session_state.data["facilitators"]])
        submitted = st.form_submit_button("Create evening")
    if submitted:
        st.session_state.data["experiences"].append(
            {
                "id": f"e{int(datetime.now().timestamp())}",
                "name": name,
                "date": str(event_date),
                "venue": venue,
                "tier": "worth it",
                "vibe": vibe,
                "capacity": 8,
                "price": price,
                "facilitator": facilitator,
                "invited": [],
                "confirmed": [],
                "act1": "Arrival and settle.",
                "act2": "Shared activity.",
                "act3": "Unwind and close.",
            }
        )
        save_data(st.session_state.data)
        st.success("Evening created.")
        st.rerun()


def facilitators_page() -> None:
    st.markdown("# FACILITATORS")
    df = df_for("facilitators")
    edited = st.data_editor(df, use_container_width=True, num_rows="dynamic")
    if st.button("Save facilitators"):
        persist_editor("facilitators", edited)
        st.success("Facilitators saved.")


def payments_page() -> None:
    st.markdown("# PAYMENTS")
    payments = df_for("payments")
    paid = payments[payments["status"] == "paid"] if not payments.empty else pd.DataFrame()
    pending = payments[payments["status"] == "pending"] if not payments.empty else pd.DataFrame()
    c1, c2, c3 = st.columns(3)
    c1.metric("paid total", money(paid["amount"].sum() if not paid.empty else 0))
    c2.metric("pending", len(pending))
    c3.metric("Razorpay mode", "stub")

    edited = st.data_editor(
        payments,
        use_container_width=True,
        num_rows="dynamic",
        column_config={"status": st.column_config.SelectboxColumn(options=["paid", "pending", "failed"])},
    )
    if st.button("Save payments"):
        persist_editor("payments", edited)
        st.success("Payments saved.")

    with st.expander("Razorpay checkout handoff"):
        st.code(
            """# Backend route idea:
POST /payments/order
  create Razorpay order with amount, member_id, experience_id
POST /payments/webhook
  verify signature, mark payment paid in Supabase, send receipt email""",
            language="python",
        )


def ai_room() -> None:
    st.markdown("# AI ROOM")
    st.caption("Groq-powered features can plug in here once GROQ_API_KEY is configured.")
    members = st.session_state.data["members"]
    selected = st.selectbox("member", [m["name"] for m in members])
    member = next(m for m in members if m["name"] == selected)
    prompt = f"Draft a warm Nook invite for {member['name']} who feels like {member['presence_tag']} and said: {member['intent']}"
    st.text_area("AI prompt", prompt, height=120)
    if st.button("Generate local draft"):
        st.write(
            f"Hi {member['name'].split()[0]}, we found a room that should feel easy to enter: small table, clear rhythm, and no forced performance. Come if it feels like the right kind of Friday."
        )
    st.info("Production version: send this prompt to a FastAPI/Express endpoint that calls Groq and logs the generated draft.")


def settings_page() -> None:
    st.markdown("# SETTINGS")
    st.write(f"Local data file: `{DATA_PATH}`")
    col1, col2 = st.columns(2)
    if col1.button("Reload demo data"):
        st.session_state.data = sample_data()
        save_data(st.session_state.data)
        st.success("Demo data reloaded.")
        st.rerun()
    export = json.dumps(st.session_state.data, indent=2)
    col2.download_button("Download backup JSON", export, file_name=f"nook_backup_{date.today()}.json")

    uploaded = st.file_uploader("Import backup JSON", type="json")
    if uploaded:
        st.session_state.data = json.loads(uploaded.read().decode("utf-8"))
        save_data(st.session_state.data)
        st.success("Backup imported.")
        st.rerun()


def main() -> None:
    apply_theme()
    require_state()
    if not st.session_state.logged_in:
        login()
        return

    page = sidebar()
    {
        "Dashboard": dashboard,
        "Real Tool Stack": stack_page,
        "Members": members_page,
        "Experiences": experiences_page,
        "Facilitators": facilitators_page,
        "Payments": payments_page,
        "AI Room": ai_room,
        "Settings": settings_page,
    }[page]()


if __name__ == "__main__":
    main()
