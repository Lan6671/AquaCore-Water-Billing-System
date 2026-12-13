from io import BytesIO
from datetime import datetime

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def draw_section_title(pdf, y, title):

    pdf.setFont("Helvetica-Bold", 11)

    pdf.drawString(40, y, title)

    y -= 5

    pdf.line(40, y, 570, y)

    pdf.setFont("Helvetica", 9)

    return y - 15


def check_page(pdf, y):

    if y < 60:
        pdf.showPage()

        pdf.setFont("Helvetica", 9)

        return 750

    return y


def generate_soa_pdf(soa):

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=letter
    )

    width, height = letter

    pdf.setTitle("Statement Of Account")

    y = 760

    # ==================================================
    # HEADER
    # ==================================================

    pdf.setFont("Helvetica-Bold", 16)

    pdf.drawCentredString(
        width / 2,
        y,
        "WATER BILLING AND COLLECTION SYSTEM"
    )

    y -= 25

    pdf.setFont("Helvetica-Bold", 14)

    pdf.drawCentredString(
        width / 2,
        y,
        "STATEMENT OF ACCOUNT"
    )

    y -= 10

    pdf.line(
        40,
        y,
        570,
        y
    )

    y -= 25

    pdf.setFont("Helvetica", 10)

    pdf.drawString(
        40,
        y,
        f"Generated Date : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    y -= 30

    # ==================================================
    # CUSTOMER INFORMATION
    # ==================================================

    y = draw_section_title(
        pdf,
        y,
        "CUSTOMER INFORMATION"
    )

    pdf.drawString(
        50,
        y,
        f"Account No : {soa['account_no']}"
    )

    y -= 18

    pdf.drawString(
        50,
        y,
        f"Customer Name : {soa['customer_name']}"
    )

    y -= 18

    pdf.drawString(
        50,
        y,
        f"Contact No : {soa['contact_no']}"
    )

    y -= 18

    pdf.drawString(
        50,
        y,
        f"Address : {soa['address']}"
    )

    y -= 30

    # ==================================================
    # ACCOUNT SUMMARY
    # ==================================================

    summary = soa["account_summary"]

    y = draw_section_title(
        pdf,
        y,
        "ACCOUNT SUMMARY"
    )

    pdf.drawString(
        50,
        y,
        f"Total Billings : {summary['total_billings']:,.2f}"
    )

    y -= 18

    pdf.drawString(
        50,
        y,
        f"Total Payments : {summary['total_payments']:,.2f}"
    )

    y -= 18

    pdf.drawString(
        50,
        y,
        f"Total Penalties : {summary['total_penalties']:,.2f}"
    )

    y -= 18

    pdf.drawString(
        50,
        y,
        f"Current Balance : {summary['current_balance']:,.2f}"
    )

    y -= 30

    # ==================================================
    # BILLING HISTORY
    # ==================================================

    y = draw_section_title(
        pdf,
        y,
        "BILLING HISTORY"
    )

    for billing in soa["billings"]:

        y = check_page(
            pdf,
            y
        )

        line = (
            f"{billing['bill_no']} | "
            f"{billing['billing_date']} | "
            f"{float(billing['total_amount_due']):,.2f} | "
            f"{billing['status_code']}"
        )

        pdf.drawString(
            50,
            y,
            line
        )

        y -= 15

    y -= 15

    # ==================================================
    # PAYMENT HISTORY
    # ==================================================

    y = draw_section_title(
        pdf,
        y,
        "PAYMENT HISTORY"
    )

    for payment in soa["payments"]:

        y = check_page(
            pdf,
            y
        )

        line = (
            f"{payment['payment_no']} | "
            f"{payment['payment_date']} | "
            f"{float(payment['amount_paid']):,.2f} | "
            f"{payment['status_code']}"
        )

        pdf.drawString(
            50,
            y,
            line
        )

        y -= 15

    y -= 15

    # ==================================================
    # PENALTY HISTORY
    # ==================================================

    y = draw_section_title(
        pdf,
        y,
        "PENALTY HISTORY"
    )

    for penalty in soa["penalties"]:

        y = check_page(
            pdf,
            y
        )

        line = (
            f"Penalty #{penalty['penalty_id']} | "
            f"{penalty['generated_date']} | "
            f"{float(penalty['penalty_amount']):,.2f} | "
            f"{penalty['status_code']}"
        )

        pdf.drawString(
            50,
            y,
            line
        )

        y -= 15

    y -= 15

    # ==================================================
    # LEDGER HISTORY
    # ==================================================

    y = draw_section_title(
        pdf,
        y,
        "LEDGER HISTORY"
    )

    for ledger in soa["ledger_entries"]:

        y = check_page(
            pdf,
            y
        )

        line = (
            f"{ledger['transaction_date']} | "
            f"{ledger['reference_type']} | "
            f"DR:{float(ledger['debit_amount']):,.2f} | "
            f"CR:{float(ledger['credit_amount']):,.2f} | "
            f"BAL:{float(ledger['running_balance']):,.2f}"
        )

        pdf.drawString(
            50,
            y,
            line
        )

        y -= 15

    y -= 25

    # ==================================================
    # CURRENT BALANCE
    # ==================================================

    pdf.line(
        40,
        y,
        570,
        y
    )

    y -= 20

    pdf.setFont(
        "Helvetica-Bold",
        12
    )

    pdf.drawString(
        40,
        y,
        f"CURRENT BALANCE : {summary['current_balance']:,.2f}"
    )

    y -= 40

    pdf.setFont(
        "Helvetica",
        8
    )

    pdf.drawString(
        40,
        y,
        "Generated by AquaCore Reporting Engine"
    )

    pdf.save()

    buffer.seek(0)

    return buffer