import "./PaymentModal.css";

function PaymentModal({ amount, onClose, onPay }) {
  return (
    <div className="payment-overlay">
      <div className="payment-modal">
        <h2>Confirm Payment</h2>

        <p>Total Amount</p>
        <h3>₹ {amount}</h3>

        <div className="payment-actions">
          <button onClick={onPay}>Pay Now</button>
          <button className="cancel-btn" onClick={onClose}>
            Cancel
          </button>
        </div>
      </div>
    </div>
  );
}

export default PaymentModal;
