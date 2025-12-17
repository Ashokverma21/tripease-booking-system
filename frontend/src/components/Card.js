function Card({ children }) {
  return (
    <div
      style={{
        background: "white",
        padding: "15px",
        borderRadius: "6px",
        boxShadow: "0 2px 6px rgba(0,0,0,0.1)",
        marginBottom: "15px",
      }}
    >
      {children}
    </div>
  );
}

export default Card;
