export default function PageHeader({
  title,
  onAdd,
  addLabel = "Add"
}) {
  return (
    <div
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        marginBottom: "20px"
      }}
    >
      <h1
        style={{
          fontSize: "36px",
          color: "#0F4C81",
          margin: 0
        }}
      >
        {title}
      </h1>

      <button
        className="btn btn-primary"
        onClick={onAdd}
      >
        + {addLabel}
      </button>
    </div>
  )
}