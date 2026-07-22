from pathlib import Path
import json
import random
import string
import streamlit as st


class bank:
    database = "database.json"
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                content = fs.read()
                data = json.loads(content) if content.strip() else []
    except Exception as err:
        st.write(f"An error occured as {err} try again")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def __generate_accountno():
        char = random.choices(string.ascii_uppercase, k=4)
        digits = random.choices(string.digits, k=8)
        acc = char + digits
        final = "".join(acc)  # list convert into string   "".join use this
        return final

    def create_account(self, name, age, mail, number, pin):
        info = {
            "name": name,
            "age": age,
            "mail": mail,
            "balance": 0,
            "accountno.": bank.__generate_accountno(),
            "number": number,
            "pin": pin,
        }

        if info["age"] < 18:
            st.error("you are a minor")
            return

        bank.data.append(info)
        bank.__update()
        st.success("account created successfully")
        st.write(f"your account number is: **{info['accountno.']}**")

    def deposit_money(self, acc_no, pin, money):
        user = [i for i in bank.data if i["pin"] == pin and i["accountno."] == acc_no]

        if user:
            if money > 100000 or money == 0:
                st.error("you  can not deposit more than 100000 rs or less than o rs:-")
            else:
                user[0]["balance"] += money
                st.success("money added successsfuly thanks visit again ")
                bank.__update()
        else:
            st.error("invalid accountno. ur pin ")

    def withdrwal_money(self, acc_no, pin, money):
        user = [i for i in bank.data if i["pin"] == pin and i["accountno."] == acc_no]

        if user:
            if money > user[0]["balance"] or money == 0:
                st.error("insufficient balance:-")
            else:
                user[0]["balance"] -= money
                st.success("money debited from your accounts ")
                bank.__update()
        else:
            st.error("invalid accountno. ur pin ")

    def check_details(self, acc_no, pin):
        user = [i for i in bank.data if i["pin"] == pin and i["accountno."] == acc_no]
        if user:
            st.success("your details are:- ")
            for i in user[0]:
                if i != "pin":
                    st.write(f"{i}:{user[0][i]}")
        else:
            st.error("invalid account no.or pin")

    def update_details(self, acc_no, pin, new_name, new_mail, new_number, new_pin):
        user = [i for i in bank.data if i["pin"] == pin and i["accountno."] == acc_no]

        if not user:
            st.error("invalid number or pin ")
            return

        newdata = {
            "name": new_name,
            "mail": new_mail,
            "number": new_number,
            "pin": new_pin,
        }

        if newdata["name"] == "":
            newdata["name"] = user[0]["name"]
        if newdata["mail"] == "":
            newdata["mail"] = user[0]["mail"]
        if newdata["number"] == "":
            newdata["number"] = str(user[0]["number"])
        if newdata["pin"] == "":
            newdata["pin"] = str(user[0]["pin"])

        newdata["pin"] = int(newdata["pin"])
        newdata["number"] = int(newdata["number"])

        for i in user[0]:
            if i in newdata:
                user[0][i] = newdata[i]
        bank.__update()
        st.success("details updated successfully")

    def delete_user(self, acc_no, pin, confirm):
        user = [i for i in bank.data if i["pin"] == pin and i["accountno."] == acc_no]

        if not user:
            st.error("invalid number or pin ")
            return

        if confirm:
            index = bank.data.index(user[0])
            bank.data.pop(index)
            bank.__update()
            st.success("account deleted")
        else:
            st.write("okk")


bank = bank()

st.title("Bank Management System")

st.write("press 1 for creating an account")
st.write("press 2 for depositing money")
st.write("press 3 for withdrawl")
st.write("press 4 for checking details ")
st.write("press 5 for updating some detail")
st.write("press 6 for deactivating your account")

check = st.selectbox(
    "tell your response:-",
    [1, 2, 3, 4, 5, 6],
    format_func=lambda x: {
        1: "1 - Create Account",
        2: "2 - Deposit Money",
        3: "3 - Withdrawl",
        4: "4 - Check Details",
        5: "5 - Update Details",
        6: "6 - Deactivate Account",
    }[x],
)

if check == 1:
    name = st.text_input("entre your name:-")
    age = st.number_input("tell your age:-", min_value=0, max_value=120, step=1)
    mail = st.text_input("entre your mail:-")
    number = st.text_input("tell your 10 digit number:-")
    pin = st.text_input("entre your 4 digit pin:-", type="password", max_chars=4)

    if st.button("Submit"):
        if len(str(pin)) != 4 or not pin.isdigit():
            st.error("your pin must be of 4 digit try again :-")
        elif not number.isdigit():
            st.error("you can only have numbers try again")
        else:
            bank.create_account(name, int(age), mail, int(number), int(pin))

if check == 2:
    acc_no = st.text_input("tell your account number:-")
    pin = st.text_input("tell your pin:-", type="password", max_chars=4)
    money = st.number_input("how much money you want to deposit:-", min_value=0, step=1)

    if st.button("Submit"):
        bank.deposit_money(acc_no, int(pin), int(money))

if check == 3:
    acc_no = st.text_input("tell your account number:-")
    pin = st.text_input("tell your pin:-", type="password", max_chars=4)
    money = st.number_input("how much money you want to withdrawl:-", min_value=0, step=1)

    if st.button("Submit"):
        bank.withdrwal_money(acc_no, int(pin), int(money))

if check == 4:
    acc_no = st.text_input("tell your account number:-")
    pin = st.text_input("tell your pin:-", type="password", max_chars=4)

    if st.button("Submit"):
        bank.check_details(acc_no, int(pin))

if check == 5:
    acc_no = st.text_input("tell your account number:-")
    pin = st.text_input("tell your pin:-", type="password", max_chars=4)
    new_name = st.text_input("entre to skip or type your new name : ")
    new_mail = st.text_input("entre to skip or type your new mail : ")
    new_number = st.text_input("entre to skip or type your new number :")
    new_pin = st.text_input("entre to skip or type your new pin : ")

    if st.button("Submit"):
        bank.update_details(acc_no, int(pin), new_name, new_mail, new_number, new_pin)

if check == 6:
    acc_no = st.text_input("tell your account number:-")
    pin = st.text_input("tell your pin:-", type="password", max_chars=4)
    st.write("are you sure press y/n")
    confirm_input = st.text_input("press (y) or (n) ")

    if st.button("Submit"):
        confirm = confirm_input.lower() == "y"
        bank.delete_user(acc_no, int(pin), confirm)