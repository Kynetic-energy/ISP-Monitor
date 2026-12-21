const themeToggle = document.getElementById("theme-toggle");

themeToggle.addEventListener("change", ()=>{
    if (themeToggle.checked) {
        document.documentElement.setAttribute("data-theme", "dark");
    } else {
        document.documentElement.setAttribute("data-theme", "light");
    }
})

fetch("/api/current")
    .then(response => {
        if (!response.ok) throw new Error("Failed to fetch current connection");
        return response
    })
    .then(response => response.json())
    .then(data =>{ 
        console.log(data);
        document.getElementById("current-timestamp").textContent = data.Timestamp;
        document.getElementById("current-ip").textContent = data.PublicIP;
        document.getElementById("current-asn").textContent = data.ASN;
        document.getElementById("current-network").textContent = data.Network;
        document.getElementById("current-event").textContent = data.Event;
    })
    .catch(error => {console.error(error);});
    