export const openRazorpay = ({ amount, onSuccess }) => {
  const options = {
    key: "rzp_test_RnaD2Y8Pko3cm1", // test key
    amount: amount * 100,
    currency: "INR",
    name: "TripEase",
    description: "Flight Booking Payment",
    handler: function (response) {
      onSuccess(response);
    },
    theme: {
      color: "#1976d2",
    },
  };

  const rzp = new window.Razorpay(options);
  rzp.open();
};
