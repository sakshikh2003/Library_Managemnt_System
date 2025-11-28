import json
import random
import string
from pathlib import Path
from datetime import datetime

import streamlit as st

# =========================
# Config
# =========================
DATABASE = "library.json"
DEFAULT_DATA = {"books": [], "members": []}


# =========================
# Helpers for Data
# =========================
def load_data():
    """Load data from JSON file or create a new one."""
    if Path(DATABASE).exists():
        with open(DATABASE, "r") as f:
            content = f.read().strip()
            if content:
                try:
                    return json.loads(content)
                except json.JSONDecodeError:
                    # Corrupted file -> reset
                    return DEFAULT_DATA.copy()
    # File doesn't exist or empty -> create
    with open(DATABASE, "w") as f:
        json.dump(DEFAULT_DATA, f, indent=4)
    return DEFAULT_DATA.copy()


def save_data(data):
    """Save data back to JSON."""
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


def gen_id(prefix="B"):
    """Generate random ID like B-AB12X or M-9ZPQ1."""
    random_id = "".join(
        random.choice(string.ascii_uppercase + string.digits) for _ in range(5)
    )
    return f"{prefix}-{random_id}"


# =========================
# Streamlit Setup
# =========================
st.set_page_config(
    page_title="Library Management System",
    page_icon="📖",
    layout="wide",
)

def set_classic_style():
    st.markdown(
        """
        <style>
        /* App background */
        html, body, [data-testid="stApp"] {
            background: #f3eee3;  /* warm beige */
            color: #2b1d13;       /* DARK brown for readable text */
            font-family: "Georgia", "Times New Roman", serif;
        }

        /* Main container */
        [data-testid="block-container"] {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1100px;
            color: #2b1d13;  /* ensure text stays dark */
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background: #e5dcc8;
            color: #2b1d13;   /* dark readable text */
            border-right: 1px solid #b8a789;
        }

        [data-testid="stSidebar"] * {
            color: #2b1d13 !important; /* force readable text */
        }

        /* Headings */
        h1, h2, h3, h4, h5 {
            color: #2b1d13 !important;
            font-family: "Georgia", "Times New Roman", serif;
        }

        /* Horizontal lines */
        hr {
            border: none;
            border-top: 1px solid #b8a789;
        }

        /* Buttons */
        .stButton > button {
            background-color: #c7b38b;
            color: #2b1d13 !important;
            border-radius: 4px;
            border: 1px solid #9f875f;
            font-family: "Georgia", serif;
        }

        .stButton > button:hover {
            background-color: #bda074;
        }

        /* Inputs */
        input, textarea, select {
            background-color: #fdf9f0 !important;
            color: #2b1d13 !important;
            border: 1px solid #a8926d !important;
            font-family: "Georgia", serif !important;
        }

        label, .stTextInput label {
            color: #2b1d13 !important;
            font-weight: 600;
        }

        /* Metrics boxes */
        [data-testid="stMetric"] {
            background: #e8ddc7;
            color: #2b1d13 !important;
            border: 1px solid #b8a789;
        }

        /* Tables */
        .dataframe, .dataframe th, .dataframe td {
            color: #2b1d13 !important;
            background: #f8f4ec !important;
            border-color: #d2c5ae !important;
        }

        /* Alerts (info/warning/etc.) */
        .stAlert {
            background: #f8f3e8 !important;
            color: #2b1d13 !important;
            border: 1px solid #c8b89f !important;
        }

        /* Fix radio and select text color */
        .stRadio > label, .stSelectbox label {
            color: #2b1d13 !important;
        }

        /* Subtle label for header */
        .subtle-label {
            color: #5b4b3a !important;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            font-size: 0.8rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

# =========================
# Title
# =========================
st.markdown(
    """
    <div style="border-bottom: 1px solid #c5bca4; padding-bottom: 0.5rem; margin-bottom: 0.8rem;">
        <div class="subtle-label">Library System</div>
        <h1 style="margin-bottom: 0.2rem;">Classic Library Management</h1>
        <p style="margin: 0; font-size: 0.95rem; color: #5b5044;">
            A quiet, old-school catalogue for your books and members.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Load data into session_state so it persists during the session
if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data

# =========================
# Sidebar Navigation
# =========================
st.sidebar.markdown("### Catalogue")
page = st.sidebar.radio(
    "",
    [
        "Dashboard",
        "Add Book",
        "List Books",
        "Add Member",
        "List Members",
        "Borrow Book",
        "Return Book",
    ],
)


# =========================
# Dashboard
# =========================
if page == "Dashboard":
    st.markdown("## Overview")
    st.write(
        "A brief summary of your library – titles, members, and circulation."
    )

    total_books = len(data["books"])
    total_copies = sum(b["total_copies"] for b in data["books"]) if data["books"] else 0
    available_copies = (
        sum(b["available_copies"] for b in data["books"]) if data["books"] else 0
    )
    total_members = len(data["members"])
    total_borrowed = total_copies - available_copies

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Book Titles", total_books)
    col2.metric("Total Copies", total_copies)
    col3.metric("Available", available_copies)
    col4.metric("Borrowed", total_borrowed)

    st.markdown("---")
    st.markdown("#### Recently Added Books")

    if data["books"]:
        recent_books = sorted(
            data["books"],
            key=lambda x: x.get("added_on", ""),
            reverse=True,
        )[:5]
        st.table(
            [
                {
                    "ID": b["book_id"],
                    "Title": b["title"],
                    "Author": b["author"],
                    "Available / Total": f"{b['available_copies']}/{b['total_copies']}",
                    "Added On": b.get("added_on", ""),
                }
                for b in recent_books
            ]
        )
    else:
        st.info("No books added yet. Use **Add Book** from the sidebar to begin.")


# =========================
# Add Book
# =========================
elif page == "Add Book":
    st.markdown("## Add a New Book")
    st.write("Record a book into the catalogue.")

    with st.form("add_book_form"):
        title = st.text_input("Title")
        author = st.text_input("Author")
        copies = st.number_input("Number of Copies", min_value=1, step=1, value=1)
        submitted = st.form_submit_button("Add Book")

    if submitted:
        if not title.strip() or not author.strip():
            st.error("Please fill in both **Title** and **Author**.")
        else:
            book = {
                "book_id": gen_id("B"),
                "title": title.strip(),
                "author": author.strip(),
                "total_copies": int(copies),
                "available_copies": int(copies),
                "added_on": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            }
            data["books"].append(book)
            save_data(data)
            st.success(f"Book **{title}** has been added to the shelves.")


# =========================
# List Books
# =========================
elif page == "List Books":
    st.markdown("## Book Catalogue")
    st.write("Browse the collection of books currently recorded.")

    if not data["books"]:
        st.info("No books available. Please add some books first.")
    else:
        with st.expander("Filter", expanded=False):
            search = st.text_input("Search by title or author", "")

        filtered = data["books"]
        if search.strip():
            s = search.strip().lower()
            filtered = [
                b
                for b in data["books"]
                if s in b["title"].lower() or s in b["author"].lower()
            ]

        table_data = [
            {
                "ID": b["book_id"],
                "Title": b["title"],
                "Author": b["author"],
                "Available": b["available_copies"],
                "Total": b["total_copies"],
                "Added On": b.get("added_on", ""),
            }
            for b in filtered
        ]

        st.dataframe(table_data, use_container_width=True)


# =========================
# Add Member
# =========================
elif page == "Add Member":
    st.markdown("## Register a Member")
    st.write("Add a reader to the membership register.")

    with st.form("add_member_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        submitted = st.form_submit_button("Add Member")

    if submitted:
        if not name.strip() or not email.strip():
            st.error("Please fill in both **Name** and **Email**.")
        else:
            member = {
                "id": gen_id("M"),
                "name": name.strip(),
                "email": email.strip(),
                "borrowed": [],
            }
            data["members"].append(member)
            save_data(data)
            st.success(f"Member **{name}** added to the register.")


# =========================
# List Members
# =========================
elif page == "List Members":
    st.markdown("## Members Register")
    st.write("View all registered members and their borrowed books.")

    if not data["members"]:
        st.info("No members registered yet. Please add a member first.")
    else:
        members_table = [
            {
                "ID": m["id"],
                "Name": m["name"],
                "Email": m["email"],
                "Books Borrowed": len(m["borrowed"]),
            }
            for m in data["members"]
        ]
        st.dataframe(members_table, use_container_width=True)

        st.markdown("---")
        st.markdown("#### Borrowed Books by Member")

        member_names = {f"{m['name']} ({m['id']})": m for m in data["members"]}
        selected_label = st.selectbox(
            "Select a member",
            ["-- Select --"] + list(member_names.keys()),
        )

        if selected_label != "-- Select --":
            member = member_names[selected_label]
            if not member["borrowed"]:
                st.info("This member has not borrowed any books yet.")
            else:
                st.table(
                    [
                        {
                            "Book": b["book_name"],
                            "Book ID": b["book_id"],
                            "Borrowed On": b["borrow_on"],
                        }
                        for b in member["borrowed"]
                    ]
                )


# =========================
# Borrow Book
# =========================
elif page == "Borrow Book":
    st.markdown("## Borrow a Book")
    st.write("Issue a book to a member.")

    if not data["members"]:
        st.warning("No members found. Please add a member first.")
    elif not data["books"]:
        st.warning("No books found. Please add books first.")
    else:
        available_books = [b for b in data["books"] if b["available_copies"] > 0]
        if not available_books:
            st.info("All books are currently borrowed. No available copies.")
        else:
            member_labels = {
                f"{m['name']} ({m['id']})": m for m in data["members"]
            }
            book_labels = {
                f"{b['title']} by {b['author']} ({b['book_id']})": b
                for b in available_books
            }

            with st.form("borrow_book_form"):
                member_label = st.selectbox("Member", list(member_labels.keys()))
                book_label = st.selectbox("Book", list(book_labels.keys()))
                submitted = st.form_submit_button("Confirm Borrow")

            if submitted:
                member = member_labels[member_label]
                book = book_labels[book_label]

                borrow_entry = {
                    "book_id": book["book_id"],
                    "book_name": book["title"],
                    "borrow_on": datetime.now().strftime("%d-%m-%Y  %H:%M:%S"),
                }

                member["borrowed"].append(borrow_entry)
                book["available_copies"] -= 1
                save_data(data)
                st.success(
                    f"**{book['title']}** has been issued to **{member['name']}**."
                )


# =========================
# Return Book
# =========================
elif page == "Return Book":
    st.markdown("## Return a Book")
    st.write("Record the return of a borrowed book.")

    if not data["members"]:
        st.warning("No members found. Please add a member first.")
    else:
        member_labels = {
            f"{m['name']} ({m['id']})": m for m in data["members"]
        }

        selected_label = st.selectbox(
            "Member",
            ["-- Select --"] + list(member_labels.keys()),
        )

        if selected_label != "-- Select --":
            member = member_labels[selected_label]

            if not member["borrowed"]:
                st.info("This member has no borrowed books to return.")
            else:
                borrowed_labels = {
                    f"{b['book_name']} ({b['book_id']}) — {b['borrow_on']}": b
                    for b in member["borrowed"]
                }

                with st.form("return_book_form"):
                    borrowed_label = st.selectbox(
                        "Borrowed Book", list(borrowed_labels.keys())
                    )
                    submitted = st.form_submit_button("Confirm Return")

                if submitted:
                    selected_borrow = borrowed_labels[borrowed_label]
                    member["borrowed"].remove(selected_borrow)

                    for bk in data["books"]:
                        if bk["book_id"] == selected_borrow["book_id"]:
                            bk["available_copies"] += 1
                            break

                    save_data(data)
                    st.success(
                        f"Return recorded for **{selected_borrow['book_name']}**."
                    )
