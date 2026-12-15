import { useState, useEffect, useRef } from "react";
import axios from "axios";
import PageHeader from "../components/crud/PageHeader";
import logo from "../assets/aquacore-logo.png";

function CashierPage() {
  const convertAmountToWords = (amount) => {
      const ones = [
        "", "ONE", "TWO", "THREE", "FOUR",
        "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"
      ];

      const teens = [
        "TEN", "ELEVEN", "TWELVE", "THIRTEEN",
        "FOURTEEN", "FIFTEEN", "SIXTEEN",
        "SEVENTEEN", "EIGHTEEN", "NINETEEN"
      ];

      const tens = [
        "", "", "TWENTY", "THIRTY", "FORTY",
        "FIFTY", "SIXTY", "SEVENTY", "EIGHTY", "NINETY"
      ];

      const numberToWords = (num) => {
        if (num === 0) return "ZERO";

        if (num < 10) return ones[num];

        if (num < 20) return teens[num - 10];

        if (num < 100) {
          return (
            tens[Math.floor(num / 10)] +
            (num % 10 ? " " + ones[num % 10] : "")
          );
        }

        if (num < 1000) {
          return (
            ones[Math.floor(num / 100)] +
            " HUNDRED" +
            (num % 100
              ? " " + numberToWords(num % 100)
              : "")
          );
        }

        if (num < 1000000) {
          return (
            numberToWords(Math.floor(num / 1000)) +
            " THOUSAND" +
            (num % 1000
              ? " " + numberToWords(num % 1000)
              : "")
          );
        }

        return String(num);
      };

      const whole = Math.floor(amount);
      const cents = Math.round((amount - whole) * 100);

      return (
        numberToWords(whole) +
        " PESOS AND " +
        String(cents).padStart(2, "0") +
        "/100 ONLY"
      );
    };
  const [searchBy, setSearchBy] = useState("customerNo");
  const [searchKeyword, setSearchKeyword] = useState("");
  const [searchResults, setSearchResults] = useState([]);
  const [selectedCustomer, setSelectedCustomer] = useState(null);
  const [customerSummary, setCustomerSummary] = useState(null);

  const [paymentDate, setPaymentDate] = useState(
    new Date().toISOString().split("T")[0]
  );
  const [amountPaid, setAmountPaid] = useState("");
  const [paymentMethod, setPaymentMethod] = useState("Cash");
  const [remarks, setRemarks] = useState("");
  const [isSaving, setIsSaving] = useState(false);
  const [latestReceipt, setLatestReceipt] = useState(null);
  const [orInquiryNo, setOrInquiryNo] = useState("");
  const [orInquiryResult, setOrInquiryResult] = useState(null);
  const searchInputRef = useRef(null);
    useEffect(() => {
    searchInputRef.current?.focus();
  }, []);
  const totalDue =
    customerSummary
      ? Number(customerSummary.current_balance)
      : 0;

  const paid =
    Number(amountPaid || 0);

  const remaining =
    totalDue - paid > 0
      ? totalDue - paid
      : 0;
  const searchCustomer = async () => {
    try {
      const response = await axios.get(
        "https://aquacore-water-billing-system.onrender.com/cashier/customer-search",
        {
          params: {
            search_by: searchBy,
            keyword: searchKeyword
          }
        }
      );

      setSearchResults(response.data);
    } catch (error) {
      console.error(error);
    }
  };
  const loadCustomerSummary = async (customerId) => {
    try {

      const response = await axios.get(
        `https://aquacore-water-billing-system.onrender.com/cashier/customer-summary/${customerId}`
      );

      console.log(
        "Customer Summary:",
        response.data
      );

      setCustomerSummary(
        response.data
      );

    } catch (error) {
      console.error(error);
    }
  };
  const searchOfficialReceipt = async () => {
  try {
    const response = await axios.get(
      `https://aquacore-water-billing-system.onrender.com/official-receipts/details/${orInquiryNo}`
    );

    setOrInquiryResult(response.data);
  } catch (error) {
    console.error(error);
    alert("Official Receipt not found.");
    setOrInquiryResult(null);
  }
};
  const receivePayment = async () => {

    if (!selectedCustomer) {
      alert("Please select a customer.");
      return;
    }

    if (!amountPaid || Number(amountPaid) <= 0) {
      alert("Please enter payment amount.");
      return;
    }

    try {

      setIsSaving(true);

      const paymentPayload = {
        payment_no:
          `PAY-${Date.now()}`,

        payment_date: paymentDate,

        customer_id:
          selectedCustomer.customer_id,

        service_connection_id:
          selectedCustomer.service_connection_id,

        payment_method_id:
          paymentMethod === "Cash"
            ? 1
            : paymentMethod === "Check"
            ? 2
            : 3,

        station_id: 1,
        cashier_id: 1,

        amount_paid:
          Number(amountPaid),

        status_code: "POSTED",

        remarks
      };

      const paymentResponse =
        await axios.post(
          "https://aquacore-water-billing-system.onrender.com/payments/",
          paymentPayload
        );

      const paymentId =
        paymentResponse.data.payment_id;
      
      const receiptPayload = {
        payment_id: paymentId,

        or_no: `OR-${new Date().getFullYear()}-${String(paymentId).padStart(6, "0")}`,

        or_date: paymentDate,

        or_amount: Number(amountPaid),

        printed_count: 0
      };

      await axios.post(
        "https://aquacore-water-billing-system.onrender.com/official-receipts/",
        receiptPayload
      );
      const paymentDetailPayload = {
        payment_id: paymentId,

        billing_id:
          customerSummary.billing_id,

        amount_applied:
          Number(amountPaid)
      };

      await axios.post(
        "https://aquacore-water-billing-system.onrender.com/payment-details/",
        paymentDetailPayload
      );
      setLatestReceipt({
        payment_id: paymentId,

        billing_id:
          customerSummary.billing_id,

        bill_no:
          customerSummary.bill_no,

        or_no:
          receiptPayload.or_no,

        amount_paid:
          Number(amountPaid)
      }); 
      

      await axios.post(
        `https://aquacore-water-billing-system.onrender.com/payments/${paymentId}/allocate`
      );

      alert(
        "Payment successfully received."
      );

      loadCustomerSummary(
        selectedCustomer.customer_id
      );

      setAmountPaid("");
      setRemarks("");

      setSelectedCustomer(null);
      setCustomerSummary(null);
      setSearchResults([]);
      setSearchKeyword("");

    } catch (error) {

      console.error(error);

      alert(
        "Payment save failed."
      );

    } finally {

      setIsSaving(false);

    }
  };

  return (
    <>
      <div
  className="d-flex justify-content-center align-items-center mb-2"
>
  <img
    src={logo}
    alt="AquaCore"
    style={{
      width: "48px",
      height: "48px",
      objectFit: "contain",
      marginRight: "12px"
    }}
  />

  <h3
    style={{
      margin: 0,
      fontWeight: "700",
      color: "#2563eb",
      letterSpacing: "1px"
    }}
  >
    CASHIER OPERATIONS
  </h3>
</div>

      <div className="row mb-3">

        {/* CUSTOMER SEARCH */}
        <div className="col-md-3">
          <div
            className="card shadow-sm"
            style={{ width: "100%" }}
          >
            <div className="card-header">
              Customer Search
            </div>

            <div className="card-body">

              <div className="mb-2">
                <label className="form-label">
                  Search Keyword
                </label>

                <input
                  ref={searchInputRef}
                  type="text"
                  className="form-control"
                  placeholder="Customer No, Name, Area"
                  value={searchKeyword}
                  onChange={(e) =>
                    setSearchKeyword(e.target.value)
                  }
                />
              </div>

              <div className="mb-2">
                <label className="form-label">
                  Search By
                </label>

                <select
                  className="form-select"
                  value={searchBy}
                  onChange={(e) =>
                    setSearchBy(e.target.value)
                  }
                >
                  <option value="customerNo">
                    Customer Number
                  </option>

                  <option value="customerName">
                    Customer Name
                  </option>

                  <option value="area">
                    Area
                  </option>
                </select>
              </div>

              <button
                className="btn btn-primary w-100"
                onClick={searchCustomer}
              >
                Search Customer
              </button>
              
              {/* SEARCH RESULTS */}
              <div className="mt-3">

                <div
                  className="card shadow-sm mt-2"
                  
                >

                  <div className="card-header">
                    Search Results
                  </div>

                  <div
                    className="card-body p-0"
                    style={{ width: "100%" }}
                  >
                    <table
                      className="table table-sm table-hover mb-0"
                      style={{
                        tableLayout: "fixed",
                        width: "100%"
                      }}
                    >

                      <thead>
                        <tr>
                          <th style={{ width: "35%" }}>
                            Cust No
                          </th>

                          <th style={{ width: "65%" }}>
                            Name
                          </th>
                        </tr>
                      </thead>

                      <tbody>
                        {searchResults.map((customer) => (
                          <tr
                            key={customer.customer_id}
                            onClick={() => {
                              setSelectedCustomer(customer);

                              loadCustomerSummary(
                                customer.customer_id
                              );
                            }}
                            style={{
                              cursor: "pointer",
                              backgroundColor:
                                selectedCustomer?.customer_id ===
                                customer.customer_id
                                  ? "#dbeafe"
                                  : "",
                              fontWeight:
                                selectedCustomer?.customer_id ===
                                customer.customer_id
                                  ? "bold"
                                  : "normal"
                            }}
                          >
                            <td>{customer.customer_no}</td>
                            <td>{customer.customer_name}</td>
                          </tr>
                        ))}
                      </tbody>

                    </table>

                  </div>

                </div>

              </div>
              <div className="mt-3">

                <div className="card shadow-sm">

                  <div className="card-header">
                    OR Inquiry
                  </div>

                  <div className="card-body p-2">

                    <div className="mb-1">

                      <label className="form-label">
                        OR Number
                      </label>

                      <input
                        type="text"
                        className="form-control"
                        value={orInquiryNo}
                        onChange={(e) =>
                          setOrInquiryNo(e.target.value)
                        }
                        placeholder="OR-2026-000014"
                      />

                    </div>

                    <button
                      className="btn btn-primary w-100"
                      onClick={searchOfficialReceipt}
                    >
                      Search
                    </button>

                  </div>

                </div>

              </div>
              
              

            </div>
          </div>
        </div>

        

        {/* CUSTOMER INFORMATION */}
        <div className="col-md-9">
          <div className="card shadow-sm">

            <div className="card-header">
              Customer Information
            </div>

            <div className="card-body">

              <div className="row">

            <div className="col-md-5 mb-2">

              <label className="form-label">
                Customer No
              </label>

              <input
                type="text"
                className="form-control"
                value={
                  selectedCustomer
                    ? `${selectedCustomer.customer_no}-${(customerSummary?.customer_class || "").charAt(0).toUpperCase()}-${customerSummary?.meter_size || ""}`
                    : ""
                }
                readOnly
              />

            </div>

            <div className="col-md-7 mb-2">

              <label className="form-label">
                Customer Name
              </label>

              <input
                type="text"
                className="form-control"
                value={
                  selectedCustomer?.customer_name || ""
                }
                readOnly
              />

            </div>     
          </div>
            <div className="row">

              <div className="col-md-3">

                <div className="border rounded p-2 bg-light">
                  <small>Area</small>
                  <div className="fw-bold">
                    {customerSummary?.zone_name || ""}
                  </div>
                </div>

              </div>

              <div className="col-md-2">

                <div className="border rounded p-2 bg-light">
                  <small>Status</small>
                  <div className="fw-bold">
                    {selectedCustomer?.status || ""}
                  </div>
                </div>

              </div>

              <div className="col-md-2">

                <div className="border rounded p-2 bg-light">
                  <small>Current Bill</small>
                  <div className="fw-bold">
                    ₱{
                      customerSummary
                        ? Number(
                            customerSummary.current_balance
                          ).toFixed(2)
                        : "0.00"
                    }
                  </div>
                </div>

              </div>

              <div className="col-md-2">

                <div className="border rounded p-2 bg-light">
                  <small>Penalty</small>
                  <div className="fw-bold text-warning">
                    ₱0.00
                  </div>
                </div>

              </div>

              <div className="col-md-3">

                <div className="border rounded p-2 bg-danger text-white">

                  <small>Total Due</small>

                  <div
                    className="fw-bold"
                    style={{
                      fontSize: "1.8rem"
                    }}
                  >
                    ₱{
                      customerSummary
                        ? Number(
                            customerSummary.current_balance
                          ).toFixed(2)
                        : "0.00"
                    }
                  </div>
                  

                </div>

              </div>

            </div>
            {/* RECEIVE PAYMENT */}
            <div className="col-md-9">

              <div className="card shadow-sm">

                <div className="card-header">
                  Receive Payment
                </div>

                <div className="card-body">

                  <div className="row">

                    <div className="col-md-3 mb-2">

                      <label className="form-label">
                        OR Number
                      </label>

                      <input
                        type="text"
                        className="form-control"
                        value="AUTO"
                        readOnly
                      />

                    </div>

                    <div className="col-md-3 mb-2">

                      <label className="form-label">
                        Payment Date
                      </label>

                      <input
                        type="date"
                        className="form-control"
                        value={paymentDate}
                        onChange={(e) =>
                          setPaymentDate(e.target.value)
                        }
                      />

                    </div>

                    <div className="col-md-3 mb-2">

                      <label className="form-label">
                        Amount Paid
                      </label>

                      <input
                        type="number"
                        className="form-control"
                        value={amountPaid}
                        onChange={(e) =>
                          setAmountPaid(e.target.value)
                        }
                      />

                    </div>

                    <div className="col-md-3 mb-2">

                      <label className="form-label">
                        Method
                      </label>

                      <select
                        className="form-select"
                        value={paymentMethod}
                        onChange={(e) =>
                          setPaymentMethod(e.target.value)
                        }
                      >
                        <option>Cash</option>
                        <option>Check</option>
                        <option>Online</option>
                      </select>

                    </div>

                    <div className="col-md-12 mb-2">

                      <label className="form-label">
                        Remarks
                      </label>

                      <textarea
                        rows="1"
                        className="form-control"
                        value={remarks}
                        onChange={(e) =>
                          setRemarks(e.target.value)
                        }
                      />

                    </div>

                  </div>

                  <div className="d-flex gap-2">

                    <button
                      className="btn btn-success"
                      onClick={receivePayment}
                      disabled={
                        isSaving ||
                        !customerSummary ||
                        Number(customerSummary.current_balance) <= 0
                      }
                    >
                      {
                        isSaving
                          ? "Saving..."
                          : "Receive Payment"
                      }
                    </button>

                    <button
                      className="btn btn-secondary"
                      onClick={() => {
                        /* existing Print OR code */
                      }}
                    >
                      Print OR
                    </button>

                  </div>

                </div>

              </div>

            </div>

              

              

            </div>
            

          </div>
        </div>
      <div className="row mt-3">
</div>  
      </div>


      {/* BOTTOM ROW */}
      
 
      
    </>
  );
}

export default CashierPage;