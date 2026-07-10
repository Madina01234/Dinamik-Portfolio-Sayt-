console.log("Portfolio loaded");




function validateForm() {
    const ad = document.getElementById("ad").value.trim();
    const email = document.getElementById("email").value.trim();
    const mesaj = document.getElementById("mesaj").value.trim();

    if (ad === "" || email === "" || mesaj === "") {
        alert("Zəhmət olmasa bütün xanaları doldurun!");
        return false; 
    }

    return true; 
}

const topBtn = document.getElementById("topBtn");

// Show the button when the user scrolls down
window.onscroll = function () {
    if (document.body.scrollTop > 100 || document.documentElement.scrollTop > 100) {
        topBtn.style.display = "block";
    } else {
        topBtn.style.display = "none";
    }
};


function topFunction() {
    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}


const hour = new Date().getHours();
let greeting;

if (hour < 12) {
    greeting = "Sabahınız xeyir!";
} else if (hour < 18) {
    greeting = "Günortanız xeyir!";
} else {
    greeting = "Axşamınız xeyir!";
}

document.getElementById("greeting").textContent = greeting;