const themeToggle = document.getElementById("theme-toggle");

themeToggle.addEventListener("change", ()=>{
    if (themeToggle.checked) {
        document.documentElement.setAttribute("data-theme", "dark");
    } else {
        document.documentElement.setAttribute("data-theme", "light");
    }
})

const refresh = document.getElementById("refresh-button");

refresh.addEventListener("click", ()=>{
    fetchCurrent()
    fetchHistory()
})


const stop = document.getElementById("stop-button");
const stopModal = document.getElementById("stop-modal");
const cancelStop = document.getElementById("cancel-stop");
const confirmStop = document.getElementById("confirm-stop");

// Open confirmation modal
stop.addEventListener("click", () => {
    stopModal.showModal();
});

// Cancel shutdown
cancelStop.addEventListener("click", () => {
    stopModal.close();
});

// Confirm shutdown
confirmStop.addEventListener("click", () => {
    stopModal.close();

    fetch("/api/stop", { method: "POST" })
        .then(response => {
            if (!response.ok) {
                throw new Error("Failed to stop ISP Monitor");
            }
            return response;
        })
        .catch(error => {
            console.error(error);
        });
});


let currentOnline = false;
let historyOnline = false;

function checkConnectionStatus() {
    if (currentOnline && historyOnline) updateConnectionStatus("Online");
    else if (currentOnline || historyOnline) updateConnectionStatus("Partial");
    else updateConnectionStatus("Offline");
}

function fetchCurrent(){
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
            currentOnline = true;
            checkConnectionStatus();
        })
        .catch(error => {console.error(error); currentOnline = false; checkConnectionStatus();});
} 

function fetchHistory(){
    fetch("/api/history")
        .then(response => {
            if (!response.ok) throw new Error("Failed to fetch connection history");
            return response
        })
        .then(response => response.json())
        .then(data => {console.log(data);
            document.getElementById("history-data").innerHTML = "";
            for (const record of data){
                const row = document.createElement("tr");
                const indexes = [record.Timestamp, record.PublicIP, record.ASN, record.Network, record.Event];
                for (const i of indexes){
                    const cell = document.createElement("td");
                    cell.textContent = i;
                    row.appendChild(cell);
                }
                document.getElementById("history-data").appendChild(row);
            }
            historyOnline = true;
            checkConnectionStatus();
        })
        .catch(error => {console.error(error); historyOnline = false; checkConnectionStatus();});
}

function updateConnectionStatus(status) {
    const statusElement = document.getElementById("connection-status");
    statusElement.textContent = status;
    if (status == "Online") statusElement.className = "navbar-status status-online";
    else if (status == "Partial") statusElement.className = "navbar-status status-partial";
    else statusElement.className = "navbar-status status-offline";
}

fetchCurrent();
fetchHistory();
setInterval(fetchCurrent, 30000);
setInterval(fetchHistory, 30000);
