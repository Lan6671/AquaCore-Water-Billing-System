export default function SearchBar({
  placeholder = "Search...",
  value,
  onChange
}) {
  return (
    <input
      type="text"
      className="form-control"
      placeholder={placeholder}
      value={value}
      onChange={onChange}
      style={{
        width: "300px"
      }}
    />
  )
}