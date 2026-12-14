import { createClient } from "https://esm.sh/genlayer-js@2.2.1";
import { studionet } from "https://esm.sh/genlayer-js@2.2.1/chains";

const CONTRACT = "0x5A4b8AB93333fAD9CC2184756418D8387bEC7d5B";
const client = createClient({ chain: studionet });
const status = document.getElementById("liveStatus");
const box = document.getElementById("audits");

function esc(s) { return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }

try {
  const raw = await client.readContract({ address: CONTRACT, functionName: "get_all_decisions", args: [] });
  const decisions = JSON.parse(String(raw));
  status.textContent = "Live read succeeded. " + decisions.length + " decision(s) stored on chain at " + CONTRACT;
  box.innerHTML = decisions.slice().reverse().map((a) => `
    <article class="audit">
      <strong>#${esc(a.id)} ${esc(a.policy_name)}</strong>
      <div><span class="verdict v-${esc(a.verdict)}">${esc(a.verdict)}</span> <strong>Payout ${esc(a.payout_percent)}%</strong></div>
      <p><em>Claim:</em> ${esc(a.claim_summary)}</p>
      <p><em>Validator reasoning:</em> ${esc(a.reasoning)}</p>
      <div class="quote">Policy page: "${esc(a.policy_quote)}"<br><a href="${esc(a.policy_url)}">${esc(a.policy_url)}</a></div>
      <div class="quote">Incident page: "${esc(a.incident_quote)}"<br><a href="${esc(a.incident_url)}">${esc(a.incident_url)}</a></div>
      <p>Submitter ${esc(a.submitter)}</p>
    </article>`).join("") || "<p>No decisions yet.</p>";
} catch (error) {
  status.textContent = "Live read is warming up. Contract evidence is linked in the README.";
  box.innerHTML = "<pre>" + esc(error && error.message ? error.message : error) + "</pre>";
}
