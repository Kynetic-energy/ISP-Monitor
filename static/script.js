const themeToggle = document.getElementById("theme-toggle");

themeToggle.addEventListener("change", ()=>{
    if (themeToggle.checked) {
        document.documentElement.setAttribute("data-theme", "dark");
    } else {
        document.documentElement.setAttribute("data-theme", "light");
    }
});

const refresh = document.getElementById("refresh-button");

refresh.addEventListener("click", ()=>{
    fetchCurrent()
    fetchHistory()
});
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
        })
        .catch(error => {console.error(error);});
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
        })
        .catch(error => {console.error(error);});
}

fetchCurrent();
fetchHistory();
setInterval(fetchCurrent, 30000);
setInterval(fetchHistory, 30000);