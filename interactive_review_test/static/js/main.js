/* ========================================
   1. Notification messages
======================================== */

document.addEventListener("DOMContentLoaded", () => {
    const messages = document.querySelectorAll(".message");

    messages.forEach((message) => {
        window.setTimeout(() => {
            message.style.transition = "opacity 0.4s ease";
            message.style.opacity = "0";

            window.setTimeout(() => {
                message.remove();
            }, 400);
        }, 5000);
    });
});
