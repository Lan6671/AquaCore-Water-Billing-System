from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from app.services.reporting_service import (
    get_collection_report_data
)

def generate_soa_pdf_v2(soa):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        """
        <para align="center">
        <b>RPG WATER DISTRICT</b><br/>
        AquaCore Water Billing System<br/><br/>
        <b>STATEMENT OF ACCOUNT</b>
        </para>
        """,
        styles["Title"]
    )

    elements.append(title)

    elements.append(
        Spacer(1, 10)
    )

    elements.append(
        Paragraph(
            f"<b>Generated Date:</b> "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 15)
    )

    # =====================================
    # CUSTOMER INFORMATION
    # =====================================

    customer_data = [
        ["CUSTOMER INFORMATION", ""],
        ["Account No", soa["account_no"]],
        ["Customer Name", soa["customer_name"]],
        ["Contact No", soa["contact_no"]],
        ["Address", soa["address"]],
    ]

    customer_table = Table(
        customer_data,
        colWidths=[140, 340]
    )

    customer_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("SPAN", (0, 0), (1, 0)),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ])
    )

    elements.append(customer_table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================
    # ACCOUNT SUMMARY
    # =====================================

    summary = soa["account_summary"]

    summary_data = [
        ["ACCOUNT SUMMARY", ""],
        ["Total Billings", f"{summary['total_billings']:,.2f}"],
        ["Total Payments", f"{summary['total_payments']:,.2f}"],
        ["Total Penalties", f"{summary['total_penalties']:,.2f}"],
        ["Current Balance", f"{summary['current_balance']:,.2f}"],
    ]

    summary_table = Table(
        summary_data,
        colWidths=[250, 170]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("SPAN", (0, 0), (1, 0)),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
            ("ALIGN", (1, 1), (1, -1), "RIGHT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )

    elements.append(summary_table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================
    # BILLING HISTORY
    # =====================================

    elements.append(
        Paragraph(
            "<b>BILLING HISTORY</b>",
            styles["Heading3"]
        )
    )

    elements.append(
        Spacer(1, 8)
    )

    billing_data = [
        [
            "Bill No",
            "Date",
            "Amount",
            "Status"
        ]
    ]

    for billing in soa["billings"]:

        billing_data.append([
            str(billing["bill_no"]),
            str(billing["billing_date"]),
            f"{float(billing['total_amount_due']):,.2f}",
            str(billing["status_code"])
        ])

    billing_table = Table(
        billing_data,
        colWidths=[110, 120, 110, 100]
    )

    billing_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (2, 1), (2, -1), "RIGHT"),
        ])
    )

    elements.append(billing_table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================
    # PAYMENT HISTORY
    # =====================================

    elements.append(
        Paragraph(
            "<b>PAYMENT HISTORY</b>",
            styles["Heading3"]
        )
    )

    elements.append(
        Spacer(1, 8)
    )

    payment_data = [
        [
            "Payment No",
            "Date",
            "Amount",
            "Status"
        ]
    ]

    for payment in soa["payments"]:

        payment_data.append([
            str(payment["payment_no"]),
            str(payment["payment_date"]),
            f"{float(payment['amount_paid']):,.2f}",
            str(payment["status_code"])
        ])

    payment_table = Table(
        payment_data,
        colWidths=[110, 120, 110, 100]
    )

    payment_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (2, 1), (2, -1), "RIGHT"),
        ])
    )

    elements.append(payment_table)

    elements.append(
    Spacer(1, 20)
)

    elements.append(
        Paragraph(
        "<b>PENALTY HISTORY</b>",
        styles["Heading3"]
    )
)

    elements.append(
    Spacer(1, 8)
)

    penalty_data = [
    [
        "Penalty ID",
        "Date",
        "Amount",
        "Status"
    ]
]

    for penalty in soa["penalties"]:

        penalty_data.append([
        str(penalty["penalty_id"]),
        str(penalty["generated_date"]),
        f"{float(penalty['penalty_amount']):,.2f}",
        str(penalty["status_code"])
    ])

    penalty_table = Table(
    penalty_data,
    colWidths=[110, 120, 110, 100]
)

    penalty_table.setStyle(
    TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (2, 1), (2, -1), "RIGHT"),
    ])
)

    elements.append(penalty_table)

    elements.append(
    Spacer(1, 20)
)

    elements.append(
    Paragraph(
        "<b>LEDGER HISTORY</b>",
        styles["Heading3"]
    )
)

    elements.append(
    Spacer(1, 8)
)

    ledger_data = [
    [
        "Date",
        "Type",
        "Debit",
        "Credit",
        "Balance"
    ]
]

    for ledger in soa["ledger_entries"]:

        ledger_data.append([
        str(ledger["transaction_date"]),
        str(ledger["reference_type"]),
        f"{float(ledger['debit_amount']):,.2f}",
        f"{float(ledger['credit_amount']):,.2f}",
        f"{float(ledger['running_balance']):,.2f}",
    ])

    ledger_table = Table(
        ledger_data,
    colWidths=[90, 90, 90, 90, 90]
)

    ledger_table.setStyle(
    TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (2, 1), (-1, -1), "RIGHT"),
    ])
)

    elements.append(ledger_table)

    elements.append(
    Spacer(1, 20)
)

    balance_data = [
    [
        "CURRENT BALANCE",
        f"{summary['current_balance']:,.2f}"
    ]
    ]

    balance_table = Table(
        balance_data,
        colWidths=[220, 120]
)

    balance_table.setStyle(
        TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
    ])
)

    elements.append(balance_table)

    elements.append(
    Spacer(1, 20)
)

    elements.append(
        Paragraph(
        f"<b>CURRENT BALANCE : "
        f"{summary['current_balance']:,.2f}</b>",
        styles["Heading2"]
    )
)

    elements.append(
    Spacer(1, 40)
)

    signature_data = [
    [
        "Prepared By",
        "Checked By",
        "Approved By"
    ],
    [
        "",
        "",
        ""
    ],
    [
        "__________________",
        "__________________",
        "__________________"
    ]
]

    signature_table = Table(
    signature_data,
    colWidths=[170, 170, 170]
)

    signature_table.setStyle(
    TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ])
)

    elements.append(signature_table)

    elements.append(
    Spacer(1, 20)
)

    elements.append(
    Paragraph(
        "Generated by AquaCore Reporting Engine",
        styles["Normal"]
    )
)
    doc.build(elements)

    buffer.seek(0)

    return buffer

def generate_collection_report_pdf(
    report_data
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        """
        <para align="center">
        <b>RPG WATER DISTRICT</b><br/>
        AquaCore Water Billing System<br/><br/>
        <b>COLLECTION REPORT</b>
        </para>
        """,
        styles["Title"]
    )

    elements.append(title)

    elements.append(
        Spacer(1, 10)
    )

    elements.append(
        Paragraph(
            f"<b>Generated Date:</b> "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            styles["Normal"]
        )
    )

    elements.append(
        Spacer(1, 15)
    )
    summary_data = [
        ["COLLECTION SUMMARY", ""],
        [
            "Transaction Count",
            str(
                report_data["transaction_count"]
            )
        ],
        [
            "Total Collections",
            f"{report_data['total_collections']:,.2f}"
        ]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[220, 180]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("SPAN", (0, 0), (1, 0)),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
            ("ALIGN", (1, 1), (1, -1), "RIGHT"),
        ])
    )

    elements.append(
        summary_table
    )

    elements.append(
        Spacer(1, 20)
    )
    elements.append(
        Paragraph(
            "<b>PAYMENT DETAILS</b>",
            styles["Heading3"]
        )
    )

    elements.append(
        Spacer(1, 8)
    )

    payment_data = [
        [
            "Payment No",
            "Date",
            "Amount",
            "Status"
        ]
    ]

    for payment in report_data["payments"]:

        payment_data.append([
            str(payment["payment_no"]),
            str(payment["payment_date"]),
            f"{float(payment['amount_paid']):,.2f}",
            str(payment["status_code"])
        ])
        payment_table = Table(
        payment_data,
        colWidths=[120, 120, 100, 100]
    )

    payment_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (2, 1), (2, -1), "RIGHT"),
        ])
    )

    elements.append(
        payment_table
    )

    elements.append(
        Spacer(1, 30)
    )

    signature_data = [
        [
            "Prepared By",
            "Checked By",
            "Approved By"
        ],
        [
            "",
            "",
            ""
        ],
        [
            "__________________",
            "__________________",
            "__________________"
        ]
    ]

    signature_table = Table(
        signature_data,
        colWidths=[170, 170, 170]
    )

    signature_table.setStyle(
        TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER")
        ])
    )

    elements.append(
        signature_table
    )

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            "Generated by AquaCore Reporting Engine",
            styles["Normal"]
        )
    )

    doc.build(elements)

    buffer.seek(0)

    return buffer
def generate_water_bill_pdf(
    water_bill
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        """
        <para align="center">
        <b>RPG WATER DISTRICT</b><br/>
        AquaCore Water Billing System<br/><br/>
        <b>WATER BILL</b>
        </para>
        """,
        styles["Title"]
    )

    elements.append(title)
    elements.append(Spacer(1, 10))

    customer_data = [
        ["CUSTOMER INFORMATION", ""],
        ["Bill No", water_bill["bill_no"]],
        ["Account No", water_bill["account_no"]],
        ["Customer No", water_bill["customer_no"]],
        ["Customer Name", water_bill["customer_name"]],
        ["Zone", water_bill["zone_name"]],
        ["Barangay", water_bill["barangay"]],
        ["Billing Date", str(water_bill["billing_date"])],
        ["Due Date", str(water_bill["due_date"])]
    ]

    customer_table = Table(
        customer_data,
        colWidths=[150, 330]
    )

    customer_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("SPAN", (0, 0), (1, 0)),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ])
    )

    elements.append(customer_table)
    elements.append(Spacer(1, 20))

    reading_data = [
        ["METER READING", ""],
        ["Previous Reading", str(water_bill["previous_reading"])],
        ["Current Reading", str(water_bill["current_reading"])],
        ["Consumption", str(water_bill["consumption"])]
    ]

    reading_table = Table(
        reading_data,
        colWidths=[180, 180]
    )

    reading_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("SPAN", (0, 0), (1, 0)),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
        ])
    )

    elements.append(reading_table)
    elements.append(Spacer(1, 20))

    details_data = [
        ["DESCRIPTION", "AMOUNT"]
    ]

    for detail in water_bill["billing_details"]:

        details_data.append([
            str(detail["description"]),
            f"{float(detail['amount']):,.2f}"
        ])

    details_data.append([
        "Penalty",
        f"{float(water_bill['penalty_amount']):,.2f}"
    ])

    details_table = Table(
        details_data,
        colWidths=[320, 120]
    )

    details_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (1, 1), (1, -1), "RIGHT"),
        ])
    )

    elements.append(details_table)
    elements.append(Spacer(1, 20))

    total_data = [
        [
            "TOTAL AMOUNT DUE",
            f"PHP {float(water_bill['total_amount_due']):,.2f}"
        ]
    ]

    total_table = Table(
        total_data,
        colWidths=[260, 180]
    )

    total_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.yellow),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 14),
            ("ALIGN", (1, 0), (1, 0), "RIGHT")
        ])
    )

    elements.append(total_table)

    elements.append(
        Spacer(1, 20)
    )

    elements.append(
        Paragraph(
            "Generated by AquaCore Reporting Engine",
            styles["Normal"]
        )
    )

    doc.build(elements)

    buffer.seek(0)

    return buffer
         

    