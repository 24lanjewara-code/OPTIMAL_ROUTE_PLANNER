// 🚚 Optimal Delivery Route Planner (Dynamic)
// Algorithm Used: Bellman–Ford
// TASK 1: Implement shortest path algorithm (Bellman–Ford)
// TASK 2: Add memoization / DP optimization (relaxation with stored distances)
// TASK 3: Provide visualization (interactive web interface + clear result display)

let cities = [];
let routes = [];

// Add City Function
function addCity() {
  const cityInput = document.getElementById("cityName");
  const city = cityInput.value.trim();

  if (city === "" || cities.includes(city)) {
    alert("Enter a valid, unique city name!");
    return;
  }

  cities.push(city);
  cityInput.value = "";
  updateCityList();
  updateSourceDropdown();
}

// Add Route (Edge)
function addRoute() {
  const routeInput = document.getElementById("routeInput").value.trim();
  const parts = routeInput.split(" ");
  if (parts.length !== 3) {
    alert("Enter route in correct format: Source Destination Cost");
    return;
  }

  const [src, dest, costStr] = parts;
  const cost = parseInt(costStr);

  if (!cities.includes(src) || !cities.includes(dest)) {
    alert("Both cities must be added first!");
    return;
  }

  if (isNaN(cost)) {
    alert("Cost must be a number!");
    return;
  }

  routes.push({ src, dest, cost });
  document.getElementById("routeInput").value = "";
  updateRouteList();
}

// Helper Functions for UI
function updateCityList() {
  const list = document.getElementById("cityList");
  list.innerHTML = "";
  cities.forEach(c => {
    const li = document.createElement("li");
    li.textContent = c;
    list.appendChild(li);
  });
}

function updateSourceDropdown() {
  const dropdown = document.getElementById("sourceCity");
  dropdown.innerHTML = "";
  cities.forEach(c => {
    const option = document.createElement("option");
    option.value = c;
    option.textContent = c;
    dropdown.appendChild(option);
  });
}

function updateRouteList() {
  const list = document.getElementById("routeList");
  list.innerHTML = "";
  routes.forEach(r => {
    const li = document.createElement("li");
    li.textContent = `${r.src} → ${r.dest} : ₹${r.cost}`;
    list.appendChild(li);
  });
}

//TASK 1: Implement Bellman–Ford Algorithm
// Bellman–Ford Algorithm
function runBellmanFord() {
  if (cities.length === 0 || routes.length === 0) {
    alert("Add cities and routes first!");
    return;
  }

  const sourceCity = document.getElementById("sourceCity").value;
  const outputDiv = document.getElementById("output");

  const INF = 99999;
  let dist = {};
  cities.forEach(c => dist[c] = INF);
  dist[sourceCity] = 0;

  // TASK 2: Add Memoization (Dynamic Programming)
  for (let i = 1; i < cities.length; i++) {
    for (let j = 0; j < routes.length; j++) {
      const { src, dest, cost } = routes[j];
      if (dist[src] !== INF && dist[src] + cost < dist[dest]) {
        dist[dest] = dist[src] + cost;  // Store optimal sub-solution
      }
    }
  }

  // Negative Weight Cycle Detection
  for (let j = 0; j < routes.length; j++) {
    const { src, dest, cost } = routes[j];
    if (dist[src] !== INF && dist[src] + cost < dist[dest]) {
      outputDiv.textContent = "⚠️ Negative cost cycle detected!";
      return;
    }
  }


  // 🎨 TASK 3: Visualization / Output Interface
  // Display readable delivery cost report
  let result = `Optimal Delivery Cost from ${sourceCity}:\n`;
  result += "----------------------------------------\n";
  cities.forEach(city => {
    if (dist[city] === INF)
      result += `${sourceCity} → ${city} : No route available\n`;
    else
      result += `${sourceCity} → ${city} : ₹${dist[city]}\n`;
  });

  outputDiv.textContent = result;
}
