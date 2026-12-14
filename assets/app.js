document.getElementById("prepare").addEventListener("click", () => {
  const payload = {
    function: "assess_claim",
    args: [
      document.getElementById("policy").value.trim(),
      document.getElementById("claim").value.trim(),
      document.getElementById("policyUrl").value.trim(),
      document.getElementById("incidentUrl").value.trim(),
    ],
  };
  document.getElementById("payload").textContent = JSON.stringify(payload, null, 2);
});
