# appka streamlit code

import streamlit as st
import management as bank

st.set_page_config(page_title="Simple Bank", page_icon="🏦", layout="centered")

st.title("🏦 Simple Bank")

menu = st.sidebar.radio(
    "Menu",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Check Details",
        "Update Details",
        "Delete Account",
    ],
)

# ---------------- Create Account ----------------
if menu == "Create Account":
    st.header("Create a new account")
    with st.form("create_account_form"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        mail = st.text_input("Email")
        number = st.text_input("10 digit phone number")
        pin = st.text_input("4 digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create Account")

    if submitted:
        if not name or not mail or not number or not pin:
            st.error("Please fill in all fields.")
        elif not number.isdigit() or len(number) != 10:
            st.error("Phone number must be exactly 10 digits.")
        elif not pin.isdigit() or len(pin) != 4:
            st.error("PIN must be exactly 4 digits.")
        else:
            ok, msg, acc_no = bank.create_account(
                name, int(age), mail, int(number), int(pin)
            )
            if ok:
                st.success(msg)
                st.info(f"Your account number is: **{acc_no}**")
            else:
                st.error(msg)

# ---------------- Deposit Money ----------------
elif menu == "Deposit Money":
    st.header("Deposit money")
    with st.form("deposit_form"):
        acc_no = st.text_input("Account number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        amount = st.number_input("Amount to deposit", min_value=0, step=100)
        submitted = st.form_submit_button("Deposit")

    if submitted:
        if not pin.isdigit():
            st.error("PIN must be numeric.")
        else:
            ok, msg = bank.deposit_money(acc_no, int(pin), int(amount))
            (st.success if ok else st.error)(msg)

# ---------------- Withdraw Money ----------------
elif menu == "Withdraw Money":
    st.header("Withdraw money")
    with st.form("withdraw_form"):
        acc_no = st.text_input("Account number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        amount = st.number_input("Amount to withdraw", min_value=0, step=100)
        submitted = st.form_submit_button("Withdraw")

    if submitted:
        if not pin.isdigit():
            st.error("PIN must be numeric.")
        else:
            ok, msg = bank.withdraw_money(acc_no, int(pin), int(amount))
            (st.success if ok else st.error)(msg)

# ---------------- Check Details ----------------
elif menu == "Check Details":
    st.header("Check account details")
    with st.form("check_form"):
        acc_no = st.text_input("Account number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Check")

    if submitted:
        if not pin.isdigit():
            st.error("PIN must be numeric.")
        else:
            ok, msg, details = bank.check_details(acc_no, int(pin))
            if ok:
                st.success(msg)
                st.table(
                    {"Field": list(details.keys()), "Value": list(details.values())}
                )
            else:
                st.error(msg)

# ---------------- Update Details ----------------
elif menu == "Update Details":
    st.header("Update account details")
    st.caption("Leave a field blank to keep it unchanged.")
    with st.form("update_form"):
        acc_no = st.text_input("Account number")
        pin = st.text_input("Current PIN", type="password", max_chars=4)
        st.divider()
        new_name = st.text_input("New name (optional)")
        new_mail = st.text_input("New email (optional)")
        new_number = st.text_input("New phone number (optional)")
        new_pin = st.text_input("New PIN (optional)", type="password", max_chars=4)
        submitted = st.form_submit_button("Update")

    if submitted:
        if not pin.isdigit():
            st.error("PIN must be numeric.")
        elif new_number and (not new_number.isdigit() or len(new_number) != 10):
            st.error("New phone number must be exactly 10 digits.")
        elif new_pin and (not new_pin.isdigit() or len(new_pin) != 4):
            st.error("New PIN must be exactly 4 digits.")
        else:
            ok, msg = bank.update_details(
                acc_no,
                int(pin),
                name=new_name or None,
                mail=new_mail or None,
                number=new_number or None,
                new_pin=new_pin or None,
            )
            (st.success if ok else st.error)(msg)

# ---------------- Delete Account ----------------
elif menu == "Delete Account":
    st.header("Delete account")
    with st.form("delete_form"):
        acc_no = st.text_input("Account number")
        pin = st.text_input("PIN", type="password", max_chars=4)
        confirm = st.checkbox("I understand this action is permanent.")
        submitted = st.form_submit_button("Delete Account")

    if submitted:
        if not pin.isdigit():
            st.error("PIN must be numeric.")
        elif not confirm:
            st.warning("Please confirm before deleting.")
        else:
            ok, msg = bank.delete_account(acc_no, int(pin))
            (st.success if ok else st.error)(msg)