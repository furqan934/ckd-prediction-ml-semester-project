document.getElementById("ckdForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const getVal = (id) => parseFloat(document.getElementById(id).value);

  const data = {
    age: getVal("age"),
    gender: parseInt(document.getElementById("gender").value),
    blood_pressure: getVal("blood_pressure"),
    specific_gravity: getVal("specific_gravity"),
    albumin: getVal("albumin"),
    sugar: getVal("sugar"),
    pus_cell: parseInt(document.getElementById("pus_cell").value),
    pus_cell_clumps: parseInt(document.getElementById("pus_cell_clumps").value),
    bacteria: parseInt(document.getElementById("bacteria").value),
    blood_glucose_random: getVal("blood_glucose_random"),
    blood_urea: getVal("blood_urea"),
    serum_creatinine: getVal("serum_creatinine"),
    sodium: getVal("sodium"),
    potassium: getVal("potassium"),
    hemoglobin: getVal("hemoglobin"),
    packed_cell_volume: getVal("packed_cell_volume"),
    white_blood_cell_count: getVal("white_blood_cell_count"),
    red_blood_cell_count: getVal("red_blood_cell_count"),
    hypertension: parseInt(document.getElementById("hypertension").value),
    diabetes_mellitus: parseInt(document.getElementById("diabetes_mellitus").value),
    coronary_artery_disease: parseInt(document.getElementById("coronary_artery_disease").value),
    appetite: parseInt(document.getElementById("appetite").value),
    anemia: parseInt(document.getElementById("anemia").value),
    pedal_edema: parseInt(document.getElementById("pedal_edema").value),
  };

  const res = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  const result = await res.json();

  // ---- Main Prediction Text ----
  document.getElementById("prediction").innerHTML =
    result.prediction === 1 ? "⚠️ CKD Detected" : "✅ No CKD Detected";

  // ---- Update Dual Bars ----
  const riskFill = document.getElementById("riskFill");
  const safeFill = document.getElementById("safeFill");
  const riskPercent = document.getElementById("riskPercent");
  const safePercent = document.getElementById("safePercent");

  const riskValue = (result.probability * 100).toFixed(1);
  const safeValue = ((1 - result.probability) * 100).toFixed(1);

  riskFill.style.width = `${riskValue}%`;
  safeFill.style.width = `${safeValue}%`;

  riskPercent.innerText = `${riskValue}%`;
  safePercent.innerText = `${safeValue}%`;

  // ---- Show Result Details ----
  const resultDetails = document.querySelector(".result-details");
  resultDetails.classList.remove("hidden");

  document.getElementById("diagnosis").innerText = result.diagnosis;
  document.getElementById("confidence").innerText = result.risk_score_percentage;
  document.getElementById("recommendation").innerText = result.recommendation;

  // ---- Probability Chart ----
  const probCtx = document.getElementById("probChart").getContext("2d");
  if (window.probChart) window.probChart.destroy();
  window.probChart = new Chart(probCtx, {
    type: "doughnut",
    data: {
      labels: ["CKD Risk", "Safe"],
      datasets: [
        {
          data: [result.probability, 1 - result.probability],
          backgroundColor: ["#e74c3c", "#2ecc71"],
          borderWidth: 0,
        },
      ],
    },
    options: { cutout: "70%" },
  });

  // ---- Feature Importance Chart ----
  const featureCtx = document.getElementById("featureChart").getContext("2d");
  if (window.featureChart) window.featureChart.destroy();
  window.featureChart = new Chart(featureCtx, {
      type: "bar",
      data: {
          labels: ["Serum Creatinine", "Hemoglobin", "Blood Urea", "Blood Pressure", "Sugar", "Sodium", "Potassium"],
          datasets: [{
              label: "Feature Importance",
              data: [0.35, 0.25, 0.2, 0.12, 0.08, 0.05, 0.04], // example weights
              backgroundColor: "#2c5364"
          }]
      },
      options: {
          indexAxis: "y",
          scales: {
              x: { max: 1, title: { display: true, text: "Importance (0-1)" } },
              y: { title: { display: true, text: "Features" } }
          },
          plugins: { legend: { display: false } }
      }
  });

});
