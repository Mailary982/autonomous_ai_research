let currentRunId = null;

function apiHeaders() {
  const headers = { "Content-Type": "application/json" };
  const key = document.getElementById("apiKeyInput").value.trim();
  if (key) headers["X-API-Key"] = key;
  return headers;
}

async function apiFetch(url, options = {}) {
  const resp = await fetch(url, { ...options, headers: { ...apiHeaders(), ...(options.headers || {}) } });
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({ detail: resp.statusText }));
    throw new Error(err.detail || resp.statusText);
  }
  return resp.json();
}

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function renderReportMarkdown(md) {
  const lines = (md || "").split("\n");
  let html = "";
  let inList = false;
  for (const raw of lines) {
    const line = raw.trim();
    if (line.startsWith("# ")) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<h1>${escapeHtml(line.slice(2))}</h1>`;
    } else if (line.startsWith("## ")) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<h2>${escapeHtml(line.slice(3))}</h2>`;
    } else if (line.startsWith("- ")) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += `<li>${formatInline(line.slice(2))}</li>`;
    } else if (line.length > 0) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<p>${formatInline(line)}</p>`;
    }
  }
  if (inList) html += "</ul>";
  return html;
}

function formatInline(text) {
  let s = escapeHtml(text);
  s = s.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
  s = s.replace(/\[ev:([0-9a-fA-F-]{36})\]/g, (_, id) => {
    return `<button type="button" class="cite-link" onclick="jumpToEvidence('${id}')">[ev:${id.slice(0, 8)}]</button>`;
  });
  return s;
}

window.jumpToEvidence = function(evidenceId) {
  activateTab("evidenceTab");
  const el = document.getElementById(`ev-${evidenceId}`);
  if (el) {
    document.querySelectorAll(".item-card.highlight").forEach(n => n.classList.remove("highlight"));
    el.classList.add("highlight");
    el.scrollIntoView({ behavior: "smooth", block: "center" });
  }
};

function activateTab(tabId) {
  document.querySelectorAll(".tab").forEach(b => b.classList.toggle("active", b.dataset.tab === tabId));
  document.querySelectorAll(".tab-panel").forEach(p => p.classList.toggle("active", p.id === tabId));
}

document.querySelectorAll(".tab").forEach(btn => {
  btn.addEventListener("click", () => activateTab(btn.dataset.tab));
});

document.querySelectorAll(".chip").forEach(chip => {
  chip.addEventListener("click", () => {
    document.getElementById("objectiveInput").value = chip.dataset.preset;
  });
});

async function loadHistory() {
  try {
    const data = await apiFetch("/api/v1/research/runs?limit=20");
    const container = document.getElementById("runHistoryList");
    if (!data.items || data.items.length === 0) {
      container.innerHTML = '<p class="muted">No runs yet.</p>';
      return;
    }
    container.innerHTML = data.items.map(r => `
      <div class="history-item ${r.id === currentRunId ? "active" : ""}" onclick="selectRun('${r.id}')">
        <div class="title">${escapeHtml(r.objective.slice(0, 68))}</div>
        <div class="badge-row">
          <span class="badge badge-${r.status}">${r.status}</span>
          <span class="badge badge-neutral">${r.workflow_mode}</span>
        </div>
      </div>
    `).join("");
  } catch (e) {
    console.error(e);
  }
}

window.selectRun = async function(runId) {
  currentRunId = runId;
  document.getElementById("emptyState").classList.add("hidden");
  document.getElementById("runWorkspace").classList.remove("hidden");
  await refreshActiveRun();
  await loadHistory();
};

async function refreshActiveRun() {
  if (!currentRunId) return;
  const [run, evPage, claimsPage, conflicts, trace] = await Promise.all([
    apiFetch(`/api/v1/research/runs/${currentRunId}`),
    apiFetch(`/api/v1/research/runs/${currentRunId}/evidence?limit=100`),
    apiFetch(`/api/v1/research/runs/${currentRunId}/claims?limit=100`),
    apiFetch(`/api/v1/research/runs/${currentRunId}/conflicts`),
    apiFetch(`/api/v1/research/runs/${currentRunId}/trace`),
  ]);
  let report = null;
  try {
    report = await apiFetch(`/api/v1/research/runs/${currentRunId}/report`);
  } catch (_) {}

  document.getElementById("runObjectiveTitle").textContent = run.objective;
  document.getElementById("runMeta").textContent =
    `Run ${run.id.slice(0, 8)} • Model: ${run.model_name} • Policy: ${run.source_policy}`;
  const statusEl = document.getElementById("runStatusBadge");
  statusEl.textContent = run.status;
  statusEl.className = `badge badge-${run.status}`;
  document.getElementById("runModeBadge").textContent = run.workflow_mode;

  const valEl = document.getElementById("runValidationBadge");
  if (report) {
    valEl.textContent = `validation: ${report.validation_status}`;
    valEl.className = `badge badge-${report.validation_status}`;
  } else {
    valEl.textContent = "validation: pending";
    valEl.className = "badge badge-neutral";
  }

  document.getElementById("kpiTasks").textContent = (run.tasks || []).length;
  document.getElementById("kpiEvidence").textContent = evPage.total;
  document.getElementById("kpiClaims").textContent = claimsPage.total;
  document.getElementById("kpiConflicts").textContent = conflicts.length;
  document.getElementById("kpiTokens").textContent = run.total_tokens;
  document.getElementById("kpiTools").textContent = run.total_tool_calls;

  document.getElementById("reportContent").innerHTML = report
    ? renderReportMarkdown(report.content_markdown)
    : '<p class="muted">Report not generated yet.</p>';

  document.getElementById("tasksList").innerHTML = (run.tasks || []).map(t => `
    <div class="item-card">
      <div class="badge-row">
        <span class="badge badge-${t.status}">${t.status}</span>
        <span class="badge badge-neutral">${escapeHtml(t.task_key)} (${escapeHtml(t.task_type)})</span>
        <span class="badge badge-neutral">retries: ${t.retry_count}/${t.max_retries}</span>
      </div>
      <div><strong>${escapeHtml(t.description)}</strong></div>
      ${t.output_summary ? `<div class="muted">${escapeHtml(t.output_summary)}</div>` : ""}
    </div>
  `).join("") || '<p class="muted">No tasks recorded.</p>';

  document.getElementById("conflictsList").innerHTML = conflicts.map(c => `
    <div class="item-card">
      <div class="badge-row"><span class="badge badge-CONFLICTED">${c.resolution_status}</span></div>
      <div><strong>${escapeHtml(c.description)}</strong></div>
      <div class="muted">${escapeHtml(c.uncertainty_note || "")}</div>
    </div>
  `).join("") || '<p class="muted">No conflicts detected.</p>';

  document.getElementById("claimsList").innerHTML = (claimsPage.items || []).map(c => `
    <div class="item-card">
      <div class="badge-row">
        <span class="badge badge-${c.status}">${c.status}</span>
        <span class="badge badge-neutral">confidence: ${(c.confidence * 100).toFixed(0)}%</span>
        <span class="badge badge-neutral">importance: ${c.importance}</span>
      </div>
      <div><strong>${escapeHtml(c.statement)}</strong></div>
      <div class="muted">${escapeHtml(c.verification_reason || "")} ${c.confidence_rationale ? "• " + escapeHtml(c.confidence_rationale) : ""}</div>
      <div style="margin-top:6px;">${(c.evidence_links || []).map(l => `<button type="button" class="cite-link" onclick="jumpToEvidence('${l.evidence_id}')">[ev:${l.evidence_id.slice(0, 8)}]</button>`).join(" ")}</div>
    </div>
  `).join("") || '<p class="muted">No claims extracted.</p>';

  document.getElementById("evidenceList").innerHTML = (evPage.items || []).map(ev => `
    <div class="item-card" id="ev-${ev.id}">
      <div class="badge-row">
        <span class="badge badge-neutral">ev:${ev.id.slice(0, 8)}</span>
        <span class="badge badge-neutral">${escapeHtml(ev.locator)}</span>
        <span class="badge badge-neutral">quality: ${ev.quality_score.toFixed(2)}</span>
      </div>
      <div>${escapeHtml(ev.excerpt)}</div>
      ${ev.source ? `<div class="muted" style="margin-top:6px;">Source: <strong>${escapeHtml(ev.source.title)}</strong> (${escapeHtml(ev.source.publisher)}) • <code>${escapeHtml(ev.source.uri)}</code></div>` : ""}
    </div>
  `).join("") || '<p class="muted">No evidence stored.</p>';

  document.getElementById("agentTraceList").innerHTML = trace.agent_executions.map(a => `
    <div class="item-card">
      <strong>${escapeHtml(a.agent_type)}</strong> • ${escapeHtml(a.model)} • ${a.status} • ${a.latency_ms}ms • ${a.tokens} tokens
    </div>
  `).join("") || '<p class="muted">No agent executions.</p>';

  document.getElementById("toolTraceList").innerHTML = trace.tool_executions.map(t => `
    <div class="item-card">
      <strong>${escapeHtml(t.tool_name)}</strong> • ${t.status} • ${t.latency_ms}ms ${t.error_message ? "• " + escapeHtml(t.error_message) : ""}
    </div>
  `).join("") || '<p class="muted">No tool executions.</p>';

  document.getElementById("auditTraceList").innerHTML = trace.audit_events.map(e => `
    <div class="item-card">
      <strong>${escapeHtml(e.event_type)}</strong> (${escapeHtml(e.actor)}) → ${escapeHtml(e.outcome)}
    </div>
  `).join("") || '<p class="muted">No audit events.</p>';
}

document.getElementById("runForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const btn = document.getElementById("submitBtn");
  btn.disabled = true;
  btn.textContent = "Running...";
  try {
    const run = await apiFetch("/api/v1/research/runs", {
      method: "POST",
      body: JSON.stringify({
        objective: document.getElementById("objectiveInput").value,
        constraints: document.getElementById("constraintsInput").value || null,
        workflow_mode: document.getElementById("workflowMode").value,
        source_policy: document.getElementById("sourcePolicy").value,
        execute_immediately: true,
      }),
    });
    await selectRun(run.id);
  } catch (err) {
    alert("Error: " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "Launch Research";
  }
});

document.getElementById("cancelRunBtn").addEventListener("click", async () => {
  if (!currentRunId) return;
  await apiFetch(`/api/v1/research/runs/${currentRunId}/cancel`, { method: "POST" });
  await refreshActiveRun();
  await loadHistory();
});

document.getElementById("resumeRunBtn").addEventListener("click", async () => {
  if (!currentRunId) return;
  await apiFetch(`/api/v1/research/runs/${currentRunId}/resume`, { method: "POST" });
  await refreshActiveRun();
  await loadHistory();
});

document.getElementById("reloadRunBtn").addEventListener("click", refreshActiveRun);
document.getElementById("refreshHistoryBtn").addEventListener("click", loadHistory);

document.getElementById("feedbackForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!currentRunId) return;
  await apiFetch(`/api/v1/research/runs/${currentRunId}/feedback`, {
    method: "POST",
    body: JSON.stringify({
      rating: Number(document.getElementById("ratingInput").value),
      useful_evidence: document.getElementById("usefulEvidenceInput").value === "true",
      reason: document.getElementById("feedbackReason").value || null,
    }),
  });
  document.getElementById("feedbackStatus").textContent = "Feedback saved!";
});

loadHistory();
