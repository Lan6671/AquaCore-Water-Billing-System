export default function DataTable({
  columns = [],
  data = [],
  renderActions
}) {
  return (
    <div className="card shadow-sm">
      <div className="card-body">
        <table className="table table-striped">
          <thead>
            <tr>
              {columns.map((column) => (
                <th key={column.key}>
                  {column.label}
                </th>
              ))}

              {renderActions && <th>Actions</th>}
            </tr>
          </thead>

          <tbody>
            {data.map((row, index) => (
              <tr key={index}>
                {columns.map((column) => (
                  <td key={column.key}>
                    {row[column.key]}
                  </td>
                ))}

                {renderActions && (
                  <td>
                    {renderActions(row)}
                  </td>
                )}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}