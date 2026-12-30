(function () {
  const works = window.AIPF_MING_WORKS || [];
  const prompts = window.AIPF_MING_EXACT_TESTED_PROMPTS || {};
  const promptHashes = window.AIPF_MING_EXACT_TESTED_PROMPT_SHA256 || {};
  const list = document.getElementById("choice-list");
  const detail = document.getElementById("detail");
  const copyButton = document.getElementById("copy-prompt");
  const statusNode = document.getElementById("copy-status");
  const fallbackNode = document.getElementById("copy-fallback");
  const fallbackArea = document.getElementById("fallback-prompt");
  const promptViewer = document.getElementById("prompt-viewer");
  let selectedId = null;

  function workById(id) {
    return works.find(function (work) { return work.id === id; });
  }

  function indexOf(id) {
    return works.findIndex(function (work) { return work.id === id; });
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
    works.forEach(function (work) {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "card";
      button.id = "choice-" + work.id;
      button.setAttribute("aria-pressed", "false");
      button.setAttribute("aria-label", work.name + ", " + work.category);
      button.innerHTML =
        '<div class="card-media"><img src="' + work.image + '" alt=""></div>' +
        '<div class="card-body">' +
          '<p class="group-label">' + work.category + "</p>" +
          "<h3>" + work.name + "</h3>" +
          '<p class="public-name">' + work.chineseTitle + "</p>" +
        "</div>";
      button.addEventListener("click", function () {
        selectWork(work.id, true, true);
      });
      list.appendChild(button);
    });
  }

  function selectWork(id, updateHash, scrollDetail) {
    const work = workById(id);
    if (!work) return;
    selectedId = id;
    works.forEach(function (item) {
      const node = document.getElementById("choice-" + item.id);
      node.setAttribute("aria-pressed", item.id === id ? "true" : "false");
    });
    detail.hidden = false;
    document.getElementById("detail-category").textContent = work.category;
    document.getElementById("detail-heading").textContent = work.name;
    document.getElementById("detail-chinese").textContent = work.chineseTitle;
    const image = document.getElementById("detail-image");
    image.src = work.image;
    image.alt = work.alt;
    document.getElementById("detail-description").textContent = work.description;
    document.getElementById("detail-inspiration").textContent = work.inspiration;
    document.getElementById("detail-limit").textContent = work.limitation;
    const text = exactPrompt(id);
    promptViewer.value = text;
    const promptLink = document.getElementById("prompt-file-link");
    promptLink.href = work.promptFile;
    promptLink.setAttribute("download", work.promptFile.split("/").pop());
    fallbackNode.hidden = true;
    fallbackArea.value = "";
    setStatus("", false);
    const prev = document.getElementById("prev-work");
    const next = document.getElementById("next-work");
    const index = indexOf(id);
    prev.disabled = index <= 0;
    next.disabled = index >= works.length - 1;
    prev.setAttribute("aria-label", index > 0 ? "Previous Work, " + works[index - 1].name : "Previous Work");
    next.setAttribute("aria-label", index < works.length - 1 ? "Next Work, " + works[index + 1].name : "Next Work");
    if (updateHash) history.replaceState(null, "", "#" + id);
    if (scrollDetail) detail.scrollIntoView({ block: "start" });
  }

  function move(delta) {
    const index = indexOf(selectedId);
    const next = works[index + delta];
    if (!next) return;
    selectWork(next.id, true, true);
    document.getElementById("detail-heading").focus();
  }

  function withTimeout(promise, ms) {
    return new Promise(function (resolve, reject) {
      const timer = setTimeout(function () {
        reject(new Error("Clipboard request did not resolve"));
      }, ms);
      promise.then(
        function (value) {
          clearTimeout(timer);
          resolve(value);
        },
        function (error) {
          clearTimeout(timer);
          reject(error);
        }
      );
    });
  }

  async function copyExactPrompt() {
    if (!selectedId) {
      setStatus("Select a work before copying its exact tested prompt.", true);
      return { ok: false, method: "none" };
    }
    const text = exactPrompt(selectedId);
    const expected = promptHashes[selectedId];
    const actual = await sha256Hex(text);
    if (actual && expected && actual !== expected) {
      setStatus("The loaded prompt does not match the frozen SHA-256. Copy was not attempted.", true);
      promptViewer.focus();
      promptViewer.select();
      return { ok: false, method: "hash-mismatch", text: text, sha256: actual };
    }
    copyButton.disabled = true;
    try {
      if (!navigator.clipboard || typeof navigator.clipboard.writeText !== "function") {
        throw new Error("Clipboard API unavailable");
      }
      await withTimeout(navigator.clipboard.writeText(text), 2500);
      let readBack = null;
      if (navigator.clipboard.readText) {
        try {
          readBack = await withTimeout(navigator.clipboard.readText(), 1500);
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
      promptViewer.focus();
      promptViewer.select();
      setStatus("Clipboard copy was blocked or did not finish. The exact tested prompt is available below for manual copy.", true);
      return { ok: false, method: "fallback", text: text, sha256: actual || expected, error: String(error) };
    } finally {
      copyButton.disabled = false;
    }
  }

  document.getElementById("prev-work").addEventListener("click", function () { move(-1); });
  document.getElementById("next-work").addEventListener("click", function () { move(1); });
  copyButton.addEventListener("click", function () { copyExactPrompt(); });

  window.AIPF_MING = {
    selectWork: selectWork,
    copyExactPrompt: copyExactPrompt,
    exactPrompt: exactPrompt,
    sha256Hex: sha256Hex,
    normalizeNewlines: normalizeNewlines,
    selectedId: function () { return selectedId; },
    move: move
  };

  function selectFromHash() {
    const initial = (location.hash || "").replace("#", "");
    if (workById(initial)) selectWork(initial, false, false);
  }

  renderChoices();
  selectFromHash();
  window.addEventListener("hashchange", selectFromHash);
})();
