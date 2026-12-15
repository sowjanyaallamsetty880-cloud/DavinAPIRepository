"""Streamlit UI for the Employee Management API."""

import os

import requests
import streamlit as st

API_URL = os.environ.get("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Employee Management", layout="wide")
st.title("Employee Management")
st.caption(f"Backend API: {API_URL}")


def api_error(response: requests.Response) -> None:
    try:
        detail = response.json().get("detail", response.text)
    except ValueError:
        detail = response.text
    st.error(f"API error {response.status_code}: {detail}")


def fetch_employees() -> list[dict] | None:
    try:
        response = requests.get(f"{API_URL}/employees", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        st.error(f"Could not reach API at {API_URL}: {exc}")
        return None


employees = fetch_employees()
if employees is None:
    st.stop()

tab_list, tab_add, tab_update, tab_delete = st.tabs(
    ["Employees", "Add", "Update", "Delete"]
)

with tab_list:
    st.button("Refresh")
    if employees:
        st.dataframe(employees, use_container_width=True, hide_index=True)
    else:
        st.info("No employees yet. Use the Add tab to create one.")

with tab_add:
    with st.form("add_form", clear_on_submit=True):
        name = st.text_input("Name")
        email = st.text_input("Email")
        department = st.text_input("Department")
        salary = st.number_input("Salary", min_value=0.01, step=1000.0)
        if st.form_submit_button("Add employee"):
            payload = {
                "name": name,
                "email": email,
                "department": department,
                "salary": salary,
            }
            response = requests.post(f"{API_URL}/employees", json=payload, timeout=5)
            if response.status_code == 201:
                st.success(f"Added employee #{response.json()['id']}")
                st.rerun()
            else:
                api_error(response)

with tab_update:
    options = {f"#{e['id']} — {e['name']}": e for e in employees}
    if not options:
        st.info("No employees to update.")
    else:
        selected = st.selectbox("Employee", list(options.keys()))
        emp = options[selected]
        with st.form("update_form"):
            name = st.text_input("Name", value=emp["name"], key=f"upd_name_{emp['id']}")
            email = st.text_input("Email", value=emp["email"], key=f"upd_email_{emp['id']}")
            department = st.text_input(
                "Department", value=emp["department"], key=f"upd_dept_{emp['id']}"
            )
            salary = st.number_input(
                "Salary",
                value=float(emp["salary"]),
                min_value=0.01,
                step=1000.0,
                key=f"upd_salary_{emp['id']}",
            )
            if st.form_submit_button("Update employee"):
                payload = {
                    "name": name,
                    "email": email,
                    "department": department,
                    "salary": salary,
                }
                response = requests.put(
                    f"{API_URL}/employees/{emp['id']}", json=payload, timeout=5
                )
                if response.status_code == 200:
                    st.success(f"Updated employee #{emp['id']}")
                    st.rerun()
                else:
                    api_error(response)

with tab_delete:
    options = {f"#{e['id']} — {e['name']}": e["id"] for e in employees}
    if not options:
        st.info("No employees to delete.")
    else:
        selected = st.selectbox("Employee", list(options.keys()), key="delete_select")
        st.warning(f"This will permanently delete {selected}.")
        if st.button("Delete employee", type="primary"):
            response = requests.delete(
                f"{API_URL}/employees/{options[selected]}", timeout=5
            )
            if response.status_code == 204:
                st.success("Deleted")
                st.rerun()
            else:
                api_error(response)
