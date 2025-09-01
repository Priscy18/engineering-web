// email.js - handles EmailJS integration

// Initialize EmailJS with your public key
(function() {
  emailjs.init("V4T4mOM-kVJjfTdv9"); // 🔁 Replace with your actual public key
})();

document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("contact-form");
  const statusMsg = document.getElementById("status-msg");

  form.addEventListener("submit", function (e) {
    e.preventDefault();

    // Show "Sending..." message
    statusMsg.classList.remove("d-none", "text-danger", "text-success");
    statusMsg.classList.add("text-info");
    statusMsg.innerText = "Sending...";

    // Send email using EmailJS
    emailjs.sendForm("service_2ftqo8p", "template_ct3jxnj", this)
      .then(function (response) {
        console.log("SUCCESS!", response.status, response.text);
        statusMsg.classList.remove("text-info");
        statusMsg.classList.add("text-success");
        statusMsg.innerText = "Message sent successfully!";
        form.reset();
      }, function (error) {
        console.log("FAILED...", error);
        statusMsg.classList.remove("text-info");
        statusMsg.classList.add("text-danger");
        statusMsg.innerText = "Failed to send message. Please try again.";
      });
  });
});
