(function () {
  const looks = window.AIPF_SALON_LOOKS || [];
  const prompts = window.AIPF_EXACT_TESTED_PROMPTS || {};
  const promptHashes = window.AIPF_EXACT_TESTED_PROMPT_SHA256 || {};
  const list = document.getElementById("choice-list");
  const detail = document.getElementById("detail");
  const copyButton = document.getElementById("copy-prompt");
  const statusNode = document.getElementById("copy-status");
  const fallbackNode = document.getElementById("copy-fallback");
  const fallbackArea = document.getElementById("fallback-prompt");
  const promptViewer = document.getElementById("prompt-viewer");
  let selectedId = null;

  function lookById(id) {
    return looks.find(function (look) { return look.id === id; });
  }

  function indexOf(id) {
    return looks.findIndex(function (look) { return look.id === id; });
  }

  function exactPrompt(id) {
    const text = prompts[id];
    if (typeof text !== "string" || !text) {
      throw new Error("The exact tested prompt is missing.");
    }
    return text;
  }

  function normalizeNewlines(text) {
    return String(text).replace(/\r\n/g, "\n").replace(/\r/g, "\n");
  }

  function framingNote(look) {
    return look.framingQualification || "";
  }

  function setStatus(message, isError) {
    statusNode.textContent = message;
    statusNode.classList.toggle("is-error", Boolean(isError));
  }

  function showFallback(text) {
    fallbackNode.hidden = false;
    fallbackArea.value = text;
    fallbackArea.focus();
    fallbackArea.select();
  }

  async function sha256Hex(text) {
    if (!window.crypto || !window.crypto.subtle) return null;
    const bytes = new TextEncoder().encode(text);
    const digest = await window.crypto.subtle.digest("SHA-256", bytes);
    return Array.from(new Uint8Array(digest)).map(function (b) {
      return b.toString(16).padStart(2, "0");
    }).join("");
  }

  function renderChoices() {
    list.innerHTML = "";
    looks.forEach(function (look) {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "card";
      button.id = "choice-" + look.id;
      button.setAttribute("aria-pressed", "false");
      button.setAttribute("aria-label", look.name + ", " + look.publicName + ", " + look.cameraLabel);
      const crop = framingNote(look);
      button.innerHTML =
        '<div class="card-media"><img src="' + look.image + '" alt=""></div>' +
        '<div class="card-body">' +
          '<p class="group-label">' + look.cameraLabel + "</p>" +
          (crop ? '<p class="partial-banner">' + crop + "</p>" : "") +
          "<h3>" + look.name + "</h3>" +
          '<p class="public-name">' + look.publicName + "</p>" +
        "</div>";
      button.addEventListener("click", function () {
        selectLook(look.id, true, true);
      });
      list.appendChild(button);
    });
  }

  function selectLook(id, updateHash, scrollDetail) {
    const look = lookById(id);
    if (!look) return;
    selectedId = id;
    looks.forEach(function (item) {
      const node = document.getElementById("choice-" + item.id);
      node.setAttribute("aria-pressed", item.id === id ? "true" : "false");
    });
    detail.hidden = false;
    document.getElementById("detail-group").textContent = look.cameraLabel;
    document.getElementById("detail-heading").textContent = look.name;
    document.getElementById("detail-public").textContent = look.publicName;
    const partial = document.getElementById("detail-partial");
    const crop = framingNote(look);
    partial.hidden = !crop;
    partial.textContent = crop;
    const image = document.getElementById("detail-image");
    image.src = look.image;
    image.alt = look.alt;
    document.getElementById("detail-description").textContent = look.description;
    document.getElementById("detail-facts").innerHTML =
      "<li><strong>Shape:</strong> " + look.silhouette + "</li>" +
      "<li><strong>Length:</strong> " + look.length + "</li>" +
      "<li><strong>Texture:</strong> " + look.texture + "</li>" +
      "<li><strong>Construction:</strong> " + look.construction + "</li>" +
      "<li><strong>View:</strong> " + look.cameraLabel + "</li>";
    document.getElementById("detail-limit").textContent = look.limitation;
    promptViewer.value = exactPrompt(id);
    fallbackNode.hidden = true;
    fallbackArea.value = "";
    setStatus("", false);
    const prev = document.getElementById("prev-look");
    const next = document.getElementById("next-look");
    const index = indexOf(id);
    prev.disabled = index <= 0;
    next.disabled = index >= looks.length - 1;
    prev.setAttribute("aria-label", index > 0 ? "Previous Look, " + looks[index - 1].name : "Previous Look");
    next.setAttribute("aria-label", index < looks.length - 1 ? "Next Look, " + looks[index + 1].name : "Next Look");
    if (updateHash) history.replaceState(null, "", "#" + id);
    if (scrollDetail) detail.scrollIntoView({ block: "start" });
  }

  function move(delta) {
    const index = indexOf(selectedId);
    const next = looks[index + delta];
    if (!next) return;
    selectLook(next.id, true, true);
    document.getElementById("detail-heading").focus();
  }

  async function copyExactPrompt() {
    if (!selectedId) {
      setStatus("Select a hairstyle before copying its exact tested prompt.", true);
      return { ok: false, method: "none" };
    }
    const text = exactPrompt(selectedId);
    const expected = promptHashes[selectedId];
    const actual = await sha256Hex(text);
    if (actual && expected && actual !== expected) {
      setStatus("The loaded prompt does not match the frozen SHA-256. Copy was not attempted.", true);
      return { ok: false, method: "hash-mismatch", text: text, sha256: actual };
    }
    copyButton.disabled = true;
    try {
      if (!navigator.clipboard || typeof navigator.clipboard.writeText !== "function") {
        throw new Error("Clipboard API unavailable");
      }
      await navigator.clipboard.writeText(text);
      let readBack = null;
      if (navigator.clipboard.readText) {
        try {
          readBack = await navigator.clipboard.readText();
        } catch (error) {
          readBack = null;
        }
      }
      if (readBack !== null && normalizeNewlines(readBack) !== normalizeNewlines(text)) {
        throw new Error("Clipboard contents did not match the exact tested prompt.");
      }
      fallbackNode.hidden = true;
      setStatus("Exact tested prompt copied.", false);
      return { ok: true, method: "clipboard", text: text, sha256: actual || expected };
    } catch (error) {
      showFallback(text);
      setStatus("Clipboard copy was blocked. The exact tested prompt is selected below for manual copy.", true);
      return { ok: false, method: "fallback", text: text, sha256: actual || expected, error: String(error) };
    } finally {
      copyButton.disabled = false;
    }
  }

  document.getElementById("prev-look").addEventListener("click", function () { move(-1); });
  document.getElementById("next-look").addEventListener("click", function () { move(1); });
  copyButton.addEventListener("click", function () { copyExactPrompt(); });

  window.AIPF_SALON = {
    selectLook: selectLook,
    copyExactPrompt: copyExactPrompt,
    exactPrompt: exactPrompt,
    sha256Hex: sha256Hex,
    normalizeNewlines: normalizeNewlines,
    selectedId: function () { return selectedId; },
    move: move
  };

  function selectFromHash() {
    const initial = (location.hash || "").replace("#", "");
    if (lookById(initial)) selectLook(initial, false, false);
  }

  renderChoices();
  selectFromHash();
  window.addEventListener("hashchange", selectFromHash);
})();
