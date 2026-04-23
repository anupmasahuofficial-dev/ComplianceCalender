import streamlit as st
import pandas as pd
from datetime import datetime, date, timedelta

# --- CONFIGURATION ---
st.set_page_config(
    page_title="Compliance Intelligence & Penalty Management System",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS STYLING (ANT DESIGN INSPIRATION) ---
st.markdown("""
<style>
    /* Main Layout */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Cards */
    .css-1r6slb0, .css-12oz5g7 {
        background-color: #ffffff;
        border-radius: 8px;
        box-shadow: 0 1px 2px -2px rgba(0, 0, 0, 0.16), 0 3px 6px 0 rgba(0, 0, 0, 0.12), 0 5px 12px 4px rgba(0, 0, 0, 0.09);
        padding: 20px;
        border: 1px solid #f0f0f0;
    }
    
    /* Metrics */
    div[data-testid="metric-container"] {
        background-color: #fafafa;
        border: 1px solid #e8e8e8;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.03);
    }
    div[data-testid="metric-container"] label {
        color: #8c8c8c;
        font-weight: 500;
        font-size: 14px;
    }
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #262626;
        font-weight: 600;
        font-size: 24px;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #1f1f1f;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    }
    
    /* Alerts/Banners */
    .alert-green { background-color: #f6ffed; border: 1px solid #b7eb8f; padding: 10px; border-radius: 4px; color: #389e0d; margin-bottom: 10px;}
    .alert-yellow { background-color: #fffbe6; border: 1px solid #ffe58f; padding: 10px; border-radius: 4px; color: #d46b08; margin-bottom: 10px;}
    .alert-red { background-color: #fff2f0; border: 1px solid #ffccc7; padding: 10px; border-radius: 4px; color: #cf1322; margin-bottom: 10px;}
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 4px 4px 0 0;
        color: #595959;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        color: #1890ff;
        border-bottom-color: #1890ff;
    }
</style>
""", unsafe_allow_html=True)

# --- STATE MANAGEMENT (CLIENTS) ---
if 'clients' not in st.session_state:
    st.session_state.clients = {
        "C001": {"name": "Acme Corp Ltd", "pan": "AACCA1234E", "gstin": "27AACCA1234E1Z5"},
        "C002": {"name": "Global Tech LLP", "pan": "AABBG4567H", "gstin": "29AABBG4567H1Z2"},
        "C003": {"name": "Sharma Traders", "pan": "ABCDE1234F", "gstin": "07ABCDE1234F1Z8"}
    }

if 'active_client' not in st.session_state:
    st.session_state.active_client = "C001"

# --- UTILITY FUNCTIONS ---
def get_days_delayed(due_date, actual_date=None):
    if not actual_date:
        actual_date = date.today()
    if actual_date > due_date:
        return (actual_date - due_date).days
    return 0

def months_between(start_date, end_date):
    if end_date <= start_date:
        return 0
    months = (end_date.year - start_date.year) * 12 + end_date.month - start_date.month
    if end_date.day > start_date.day:
        months += 1
    return max(1, months)  # Part of month is considered full month

# --- MODULES ---

def module_dashboard():
    st.title("📊 Smart Compliance Dashboard")
    st.markdown("Overview of tax compliance status, upcoming deadlines, and identified risks.")
    
    # Active Client Context
    client = st.session_state.clients[st.session_state.active_client]
    st.caption(f"**Current Client:** {client['name']} | **PAN:** {client['pan']} | **GSTIN:** {client['gstin']}")
    
    # High-level Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(label="Total Pending Filings", value="3", delta="-1 from last month", delta_color="normal")
    with col2:
        st.metric(label="Accrued Penalties", value="₹ 4,500", delta="₹ 500 increase", delta_color="inverse")
    with col3:
        st.metric(label="Advance Tax Shortfall", value="₹ 12,000", delta="Needs Attention", delta_color="inverse")
    with col4:
        st.metric(label="Compliance Score", value="85/100", delta="+5%", delta_color="normal")
        
    st.divider()
    
    # Alerts System
    st.subheader("🚨 Automated Alert System")
    today = date.today()
    if today.day > 10 and today.day <= 20:
        st.markdown(f'<div class="alert-yellow">🔔 <b>GSTR-3B:</b> Filing due in {20 - today.day} days (20th of month).</div>', unsafe_allow_html=True)
    elif today.day > 20:
        st.markdown(f'<div class="alert-red">⚠️ <b>GSTR-3B:</b> Overdue by {today.day - 20} days! Penalties accruing.</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="alert-green">✅ <b>TDS Returns:</b> Q3 Filed successfully. Next due: 31 May.</div>', unsafe_allow_html=True)
    st.markdown('<div class="alert-yellow">🔔 <b>Advance Tax:</b> Next installment due on 15 June.</div>', unsafe_allow_html=True)
    
    st.divider()
    
    # Document Checklist
    st.subheader("📋 Document Checklist")
    colA, colB, colC = st.columns(3)
    with colA:
        st.checkbox("GST Purchase Register (GSTR-2B Recon)", value=True)
        st.checkbox("GST Sales Register (GSTR-1)")
        st.checkbox("E-Way Bill Log")
    with colB:
        st.checkbox("TDS Challans (Monthly)")
        st.checkbox("15G/15H Declarations")
        st.checkbox("Lower Deduction Certificates")
    with colC:
        st.checkbox("Bank Statements (Advance Tax)")
        st.checkbox("Capital Gains Statement")
        st.checkbox("Form 26AS / AIS / TIS Download")

def module_gst():
    st.title("🏛️ GST Compliance Engine")
    st.markdown("Calculate Late Fees (Sec 47) and Interest (Sec 50) under CGST Act.")
    
    tab1, tab2, tab3 = st.tabs(["GSTR-3B", "GSTR-1", "GSTR-9 (Annual)"])
    
    with tab1:
        st.subheader("GSTR-3B Late Fee & Interest Calculator")
        col1, col2 = st.columns(2)
        
        with col1:
            tax_liability = st.number_input("Total Tax Liability (CGST + SGST + IGST)", min_value=0.0, value=50000.0, step=1000.0)
            is_nil_return = st.checkbox("Is it a NIL Return?", value=False)
            
            # Default to previous month's 20th
            today = date.today()
            first_of_this_month = today.replace(day=1)
            last_month_end = first_of_this_month - timedelta(days=1)
            default_due_date = last_month_end.replace(day=20)
            
            due_date = st.date_input("Due Date", value=default_due_date)
            filing_date = st.date_input("Actual/Expected Filing Date", value=today)
            
        with col2:
            with st.container():
                st.markdown("#### Calculations")
                delay = get_days_delayed(due_date, filing_date)
                st.metric("Days Delayed", delay)
                
                # Sec 47 Late Fee
                # ₹50/day (₹25 CGST + ₹25 SGST) or ₹20/day for NIL
                daily_rate = 20 if is_nil_return else 50
                max_cap = 500 if is_nil_return else 5000
                
                calculated_late_fee = delay * daily_rate
                late_fee = min(calculated_late_fee, max_cap)
                
                # Sec 50(1) Interest @ 18% p.a.
                cash_liability = st.number_input("Tax paid through Cash Ledger", min_value=0.0, value=tax_liability, max_value=tax_liability)
                interest = 0.0
                if delay > 0 and not is_nil_return:
                    interest = round(cash_liability * 0.18 * (delay / 365), 2)
                
                c1, c2 = st.columns(2)
                c1.metric("Total Late Fee (Sec 47)", f"₹ {late_fee:,.2f}")
                c2.metric("Total Interest (Sec 50 @ 18%)", f"₹ {interest:,.2f}")
                
                st.info(f"**Total Payable Penalty + Interest:** ₹ {late_fee + interest:,.2f}")
            
        with st.expander("📝 See Tax Law References"):
            st.markdown("""
            - **Section 47 of CGST Act:** Levy of late fee. General rate is ₹50 per day. For NIL return, it is ₹20 per day. Maximum cap applies based on turnover (Standard cap simulated as ₹5,000 / ₹500 for NIL).
            - **Section 50(1) of CGST Act:** Interest on delayed payment of tax at 18% p.a.
            - *Proviso to Sec 50(1):* Interest is levied only on the portion of tax paid by debiting the electronic cash ledger, provided the return is filed after the due date.
            """)
            
    with tab2:
        st.info("GSTR-1 Late Fee follows Section 47 logic similar to GSTR-3B. Ensure filing before 11th of succeeding month.")
        
    with tab3:
        st.info("GSTR-9 Late fee is ₹200 per day (₹100 CGST + ₹100 SGST) capped at 0.5% of turnover in State/UT.")

def module_tds():
    st.title("✂️ TDS / TCS Module")
    st.markdown("Manage Monthly Payments and Quarterly Returns.")
    
    st.subheader("Late Fee (Sec 234E) & Interest (Sec 201(1A)) Calculator")
    
    col1, col2 = st.columns(2)
    with col1:
        tds_amount = st.number_input("TDS Amount Deducted", min_value=0.0, value=15000.0)
        deduction_date = st.date_input("Date of Deduction", value=date(2025, 5, 15))
        
        # Calculate payment due date (7th of next month, except March which is 30th April)
        if deduction_date.month == 3:
            payment_due_date = date(deduction_date.year, 4, 30)
        else:
            if deduction_date.month == 12:
                payment_due_date = date(deduction_date.year + 1, 1, 7)
            else:
                payment_due_date = date(deduction_date.year, deduction_date.month + 1, 7)
                
        st.write(f"**Payment Due Date:** {payment_due_date.strftime('%d %b %Y')}")
        actual_payment_date = st.date_input("Actual Date of Payment", value=date(2025, 6, 10))
        
        st.markdown("---")
        return_due_date = st.date_input("Return Filing Due Date (Form 26Q/24Q)", value=date(2025, 7, 31))
        actual_return_date = st.date_input("Actual Date of Return Filing", value=date(2025, 8, 15))

    with col2:
        with st.container():
            st.markdown("#### Calculations")
            
            # 1. Interest u/s 201(1A)
            interest_201 = 0.0
            if actual_payment_date > payment_due_date:
                months_delayed = months_between(deduction_date, actual_payment_date)
                interest_201 = round(tds_amount * 0.015 * months_delayed, 2)
                
            st.metric("Interest under Sec 201(1A) [1.5% p.m.]", f"₹ {interest_201:,.2f}")
            
            # 2. Late Fee u/s 234E
            delay_return = get_days_delayed(return_due_date, actual_return_date)
            st.metric("Return Delayed By (Days)", delay_return)
            
            late_fee_234e = 0.0
            if delay_return > 0:
                calculated_234e = delay_return * 200
                late_fee_234e = min(calculated_234e, tds_amount)
                
            st.metric("Late Fee under Sec 234E [₹200/day]", f"₹ {late_fee_234e:,.2f}")
            
            st.error(f"**Total Extra Burden:** ₹ {interest_201 + late_fee_234e:,.2f}")

    with st.expander("📝 See Tax Law References"):
        st.markdown("""
        - **Section 201(1A) of Income Tax Act:** Interest for default in deduction/payment of TDS. 
          - 1% per month or part of month from date deductible to date of deduction.
          - 1.5% per month or part of month from date deducted to date of payment.
        - **Section 234E of Income Tax Act:** Fee for default in furnishing TDS statements. ₹200 for every day during which failure continues, not exceeding the amount of TDS.
        """)

def module_advance_tax():
    st.title("🔮 Advance Tax Intelligence")
    st.markdown("Calculate Installments and Interest under Section 234B & 234C.")
    
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.subheader("Tax Liability Estimation")
        fy_year = st.selectbox("Financial Year", ["2024-25", "2025-26", "2026-27"], index=1)
        est_tax_liability = st.number_input("Estimated Tax Liability for Year", min_value=0.0, value=500000.0, step=10000.0)
        tds_tcs_credit = st.number_input("Estimated TDS / TCS Credit", min_value=0.0, value=150000.0, step=5000.0)
        
        net_liability = max(0, est_tax_liability - tds_tcs_credit)
        st.metric("Net Advance Tax Liability", f"₹ {net_liability:,.2f}")
        
        if net_liability < 10000:
            st.success("Advance Tax is not applicable (Net Liability < ₹10,000).")
            return
            
    with col2:
        st.subheader("Installment Schedule & 234C Simulation")
        
        # Structure: [Deadline, Cumulative %, Actual Paid]
        c_head1, c_head2, c_head3 = st.columns(3)
        with c_head1: st.write("**Deadline**")
        with c_head2: st.write("**Required (Cumulative)**")
        with c_head3: st.write("**Actual Paid (₹)**")
        
        col_a1, col_b1, col_c1 = st.columns(3)
        with col_a1: st.write("15 Jun (Q1)")
        with col_b1: st.write("15% (₹ {:,.0f})".format(net_liability * 0.15))
        with col_c1: paid_q1 = st.number_input("Paid by Q1", value=0.0, label_visibility="collapsed")
        
        col_a2, col_b2, col_c2 = st.columns(3)
        with col_a2: st.write("15 Sep (Q2)")
        with col_b2: st.write("45% (₹ {:,.0f})".format(net_liability * 0.45))
        with col_c2: paid_q2 = st.number_input("Paid by Q2", value=0.0, label_visibility="collapsed")
        
        col_a3, col_b3, col_c3 = st.columns(3)
        with col_a3: st.write("15 Dec (Q3)")
        with col_b3: st.write("75% (₹ {:,.0f})".format(net_liability * 0.75))
        with col_c3: paid_q3 = st.number_input("Paid by Q3", value=0.0, label_visibility="collapsed")
        
        col_a4, col_b4, col_c4 = st.columns(3)
        with col_a4: st.write("15 Mar (Q4)")
        with col_b4: st.write("100% (₹ {:,.0f})".format(net_liability * 1.0))
        with col_c4: paid_q4 = st.number_input("Paid by Q4", value=0.0, label_visibility="collapsed")
        
        # 234C Calculation
        int_234c = 0.0
        
        cum_paid_q1 = paid_q1
        shortfall_q1 = max(0, (net_liability * 0.15) - cum_paid_q1)
        if cum_paid_q1 < (net_liability * 0.12): # 12% relaxation
            int_234c += shortfall_q1 * 0.01 * 3 
            
        cum_paid_q2 = cum_paid_q1 + paid_q2
        shortfall_q2 = max(0, (net_liability * 0.45) - cum_paid_q2)
        if cum_paid_q2 < (net_liability * 0.36): # 36% relaxation
            int_234c += shortfall_q2 * 0.01 * 3
            
        cum_paid_q3 = cum_paid_q2 + paid_q3
        shortfall_q3 = max(0, (net_liability * 0.75) - cum_paid_q3)
        if shortfall_q3 > 0:
            int_234c += shortfall_q3 * 0.01 * 3
            
        cum_paid_q4 = cum_paid_q3 + paid_q4
        shortfall_q4 = max(0, net_liability - cum_paid_q4)
        if shortfall_q4 > 0:
            int_234c += shortfall_q4 * 0.01 * 1 
            
        # 234B Calculation
        int_234b = 0.0
        if cum_paid_q4 < (net_liability * 0.90):
            st.warning("⚠️ Total advance tax paid is less than 90% of assessed tax. Sec 234B applies.")
            months_delayed_234b = st.slider("Months from April 1 to Assessment", 1, 24, 4)
            int_234b = shortfall_q4 * 0.01 * months_delayed_234b
            
        st.markdown("---")
        m1, m2 = st.columns(2)
        m1.metric("Sec 234C Interest (Deferment)", f"₹ {int_234c:,.2f}")
        m2.metric("Sec 234B Interest (Shortfall)", f"₹ {int_234b:,.2f}")
        st.error(f"**Total Advance Tax Interest Burden:** ₹ {int_234c + int_234b:,.2f}")

    with st.expander("📝 See Tax Law References"):
        st.markdown("""
        - **Section 234B of Income Tax Act:** Interest for defaults in payment of advance tax. Applies if advance tax paid is less than 90% of assessed tax. Rate is 1% per month from April 1.
        - **Section 234C of Income Tax Act:** Interest for deferment of advance tax. 1% per month for 3 months (except last installment which is 1 month) on shortfall of required percentage.
        """)

def module_itr_penalties():
    st.title("⚖️ Income Tax Returns (ITR) Penalties")
    st.markdown("Calculate Late Fees under Sec 234F and Interest under Sec 234A.")
    
    col1, col2 = st.columns(2)
    with col1:
        total_income = st.number_input("Total Taxable Income", min_value=0.0, value=600000.0)
        unpaid_tax = st.number_input("Unpaid Tax Liability on Due Date", min_value=0.0, value=25000.0)
        
        itr_due_date = st.date_input("ITR Due Date", value=date(2025, 7, 31))
        actual_filing_date = st.date_input("Actual/Expected Filing Date", value=date(2025, 12, 10))
        
    with col2:
        with st.container():
            st.markdown("#### Calculations")
            delay_days = get_days_delayed(itr_due_date, actual_filing_date)
            
            # Section 234F - Late filing fee
            fee_234f = 0
            if delay_days > 0:
                if total_income <= 500000:
                    fee_234f = 1000
                else:
                    fee_234f = 5000
                    
            st.metric("Sec 234F Late Fee", f"₹ {fee_234f:,.2f}")
            
            # Section 234A - Interest on late filing
            int_234a = 0.0
            if delay_days > 0 and unpaid_tax > 0:
                months_delayed = months_between(itr_due_date, actual_filing_date)
                int_234a = unpaid_tax * 0.01 * months_delayed
                
            st.metric("Sec 234A Interest [1% p.m.]", f"₹ {int_234a:,.2f}")
            
            st.error(f"**Total Payable at Filing (Penalty + Tax):** ₹ {fee_234f + int_234a + unpaid_tax:,.2f}")

    with st.expander("📝 See Tax Law References"):
        st.markdown("""
        - **Section 234A of Income Tax Act:** Interest for defaults in furnishing return of income. 1% per month or part of month on tax on total income as reduced by advance tax/TDS.
        - **Section 234F of Income Tax Act:** Fee for default in furnishing return of income. Maximum ₹5,000. Restricted to ₹1,000 if total income does not exceed ₹5 Lakhs.
        """)


def client_manager():
    st.sidebar.markdown("---")
    st.sidebar.subheader("🏢 Client Management")
    
    # Client Selector
    client_ids = list(st.session_state.clients.keys())
    client_names = [f"{st.session_state.clients[cid]['name']} ({cid})" for cid in client_ids]
    
    selected_name = st.sidebar.selectbox("Switch Client", client_names)
    selected_id = selected_name.split("(")[-1].replace(")", "")
    
    st.session_state.active_client = selected_id
    
    with st.sidebar.expander("➕ Add New Client"):
        with st.form("new_client_form"):
            n_name = st.text_input("Entity Name")
            n_pan = st.text_input("PAN")
            n_gstin = st.text_input("GSTIN")
            if st.form_submit_button("Add Client"):
                if n_name and n_pan:
                    new_id = f"C{len(st.session_state.clients)+1:03d}"
                    st.session_state.clients[new_id] = {"name": n_name, "pan": n_pan, "gstin": n_gstin}
                    st.sidebar.success("Added!")
                    st.rerun()

# --- MAIN APP ROUTING ---
def main():
    st.sidebar.title("ComplyIntel Pro")
    st.sidebar.caption("Chartered Accountant Tool")
    
    menu = [
        "📊 Smart Dashboard", 
        "🏛️ GST Compliance", 
        "✂️ TDS / TCS Module", 
        "🔮 Advance Tax",
        "⚖️ ITR Penalties"
    ]
    choice = st.sidebar.radio("Navigation", menu)
    
    client_manager()
    
    if choice == "📊 Smart Dashboard":
        module_dashboard()
    elif choice == "🏛️ GST Compliance":
        module_gst()
    elif choice == "✂️ TDS / TCS Module":
        module_tds()
    elif choice == "🔮 Advance Tax":
        module_advance_tax()
    elif choice == "⚖️ ITR Penalties":
        module_itr_penalties()
        
    st.sidebar.markdown("---")
    st.sidebar.info("As per IT Act 1961 & CGST Act 2017 (Updated)")

if __name__ == "__main__":
    main()
