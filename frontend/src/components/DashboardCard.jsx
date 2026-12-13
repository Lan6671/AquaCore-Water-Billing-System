function DashboardCard({
  title,
  value,
  subtitle = "Real-time Summary"
}) {
  return (
    <div
      className="card shadow-sm"
      style={{
        border: "none",
        borderRadius: "16px",
        borderTop: "4px solid #0d6efd",
        minHeight: "120px",
        transition: "0.3s"
      }}
    >
      <div className="card-body">
        <div
          style={{
            fontSize: "14px",
            color: "#6c757d",
            fontWeight: "600",
            marginBottom: "10px"
          }}
        >
          {title}
        </div>

        <div
          style={{
            fontSize: "42px",
            fontWeight: "700",
            color: "#0F4C81",
            lineHeight: "1"
          }}
        >
          {value}
        </div>

        <div
          style={{
            marginTop: "10px",
            fontSize: "12px",
            color: "#6c757d",
            fontWeight: "500"
          }}
        >
          {subtitle}
        </div>
      </div>
    </div>
  );
}

export default DashboardCard;