
import streamlit as st

from expense_tracker import (
    add_expense,
    search_expense,
    delete_expense,
    update_expense,
    view_all_expenses,
    spending_summary,
    expense_highlights,
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# ---------------- SESSION STORAGE ----------------

# Each visitor gets their own independent expense dictionary.
# Data remains available during the current Streamlit session.

if "expenses" not in st.session_state:
    st.session_state.expenses = {}

expenses = st.session_state.expenses


def refresh():
    st.rerun()


# ---------------- MAIN DASHBOARD ----------------

st.title("💰 My Personal Expense Tracker")
st.write("Track, manage and understand your daily spending.")

st.divider()

# ---------------- 1. ADD EXPENSE ----------------

st.header("1. Add an Expense")

with st.form("add_form", clear_on_submit=True):

    name = st.text_input("Expense Name")

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    category = st.text_input("Category", value="Food")

    submitted = st.form_submit_button("Add Expense")

    if submitted:

        if not name.strip():
            st.error("Please enter an expense name.")

        elif amount <= 0:
            st.error("Please enter an amount greater than zero.")

        else:
            success, message = add_expense(
                expenses,
                category.strip(),
                name.strip(),
                amount
            )

            if success:
                st.success(message)
                refresh()
            else:
                st.error(message)


st.divider()

# ---------------- 2. VIEW ALL EXPENSES ----------------

st.header("2. Your Expenses")

rows = view_all_expenses(expenses)

if rows:
    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("Your expense list is empty. Start by adding an expense!")

# ---------------- 3. SPENDING SUMMARY ----------------

st.header("3. Spending Summary")

summary, total = spending_summary(expenses)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Spending", f"₹{total:,.2f}")

with col2:
    st.metric("Number of Expenses", len(rows))

if summary:
    st.subheader("Category-wise Spending")
    st.bar_chart(summary)

st.divider()

# ---------------- 4. SEARCH EXPENSE ----------------

st.header("4. Search an Expense")

with st.form("search_form"):

    search_name = st.text_input("Enter expense name")

    search_clicked = st.form_submit_button("Search")

    if search_clicked:

        if not search_name.strip():
            st.warning("Enter an expense name first.")

        else:
            result = search_expense(
                expenses,
                search_name.strip()
            )

            if result is not None:

                found_category, found_amount = result

                st.success(
                    f"{search_name} costs ₹{found_amount:,.2f} "
                    f"in {found_category}."
                )

            else:
                st.warning("Expense not found.")


st.divider()

# ---------------- 5. SEARCH CATEGORY ----------------

st.header("5. Search by Category")

if expenses:

    selected_category = st.selectbox(
        "Choose a category",
        list(expenses.keys()),
        key="category_search"
    )

    category_rows = [
        {"Expense": name, "Amount (₹)": amount}
        for name, amount in expenses[selected_category].items()
    ]

    st.dataframe(
        category_rows,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("Add an expense to explore your categories.")


st.divider()

# ---------------- 6. UPDATE EXPENSE ----------------

st.header("6. Update an Expense")

expense_options = [
    (category, name)
    for category, items in expenses.items()
    for name in items
]

if expense_options:

    selected = st.selectbox(
        "Choose an expense to update",
        expense_options,
        format_func=lambda item: f"{item[0]} — {item[1]}",
        key="update_selection"
    )

    old_category, old_name = selected

    old_amount = expenses[old_category][old_name]

    with st.form("update_form"):

        new_name = st.text_input(
            "New expense name",
            value=old_name
        )

        new_amount = st.number_input(
            "New amount (₹)",
            min_value=0.0,
            value=float(old_amount),
            step=10.0
        )

        new_category = st.text_input(
            "New category",
            value=old_category
        )

        update_clicked = st.form_submit_button("Update Expense")

        if update_clicked:

            if not new_name.strip():
                st.error("Expense name cannot be empty.")

            elif new_amount <= 0:
                st.error("Amount must be greater than zero.")

            else:
                success, message = update_expense(
                    expenses,
                    old_name,
                    new_name.strip(),
                    new_amount,
                    new_category.strip()
                )

                if success:
                    st.success(message)
                    refresh()
                else:
                    st.error(message)

else:
    st.info("No expenses available to update.")


st.divider()

# ---------------- 7. DELETE EXPENSE ----------------

st.header("7. Delete an Expense")

if expense_options:

    selected_delete = st.selectbox(
        "Choose an expense to delete",
        expense_options,
        format_func=lambda item: f"{item[0]} — {item[1]}",
        key="delete_selection"
    )

    if st.button("Delete Selected Expense"):

        delete_category, delete_name = selected_delete

        success, message = delete_expense(
            expenses,
            delete_name
        )

        if success:
            st.success(message)
            refresh()
        else:
            st.error(message)

else:
    st.info("There are no expenses to delete.")


st.divider()

# ---------------- 8. EXPENSE HIGHLIGHTS ----------------

st.header("8. Expense Highlights")

highest, lowest = expense_highlights(expenses)

if highest is not None:

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Highest Expense")
        st.write(f"**{highest[1]}**")
        st.write(f"Category: {highest[0]}")
        st.metric("Amount", f"₹{highest[2]:,.2f}")

    with col2:
        st.subheader("Lowest Expense")
        st.write(f"**{lowest[1]}**")
        st.write(f"Category: {lowest[0]}")
        st.metric("Amount", f"₹{lowest[2]:,.2f}")

else:
    st.info("Add expenses to see your spending highlights.")


# ---------------- FOOTER ----------------

st.divider()

st.caption("Personal Expense Tracker | Built with Python and Streamlit")
