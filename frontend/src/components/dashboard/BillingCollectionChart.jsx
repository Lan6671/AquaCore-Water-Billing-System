import {
    Chart as ChartJS,
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend
} from "chart.js";

import { Bar } from "react-chartjs-2";

ChartJS.register(
    CategoryScale,
    LinearScale,
    BarElement,
    Title,
    Tooltip,
    Legend
);

function BillingCollectionChart({
    billingTotal = 0,
    collectionTotal = 0
}) {
    const data = {
        labels: ["Billing", "Collection"],
        datasets: [
            {
                label: "Amount (₱)",
                data: [
                    billingTotal,
                    collectionTotal
                ],
                backgroundColor: [
                        "#3B82F6",
                        "#10B981"
                ],
                borderColor: [
                    "#0a58ca",
                    "#146c43"
                ],
                borderWidth: 1
            }
        ]
    };

    const options = {
    responsive: true,
    maintainAspectRatio: false,

    plugins: {
        legend: {
            display: false
        },
        title: {
            display: true,
            text: "Billing vs Collection"
        }
    },

    scales: {
        y: {
            ticks: {
                callback: function (value) {
                    return "₱" + Number(value).toLocaleString()
                }
            }
        }
    }
}

    return (
        <div className="card shadow-sm border-0">
            <div className="card-header bg-white">
                <h5 className="mb-0">
                    Billing vs Collection
                </h5>
            </div>

            <div className="card-body">
                <div style={{ height: "280px" }}>
                    <Bar
                        data={data}
                        options={options}
                    />
                </div>
            </div>
        </div>
    );
}

export default BillingCollectionChart;