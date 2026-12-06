(function () {
  const backlog = document.getElementById("backlog-list");
  const status = document.querySelector('[data-testid="status"]');
  let dragged = null;

  function setStatus(text) {
    if (status) status.textContent = text;
  }

  function onDragStart(event) {
    const task = event.target.closest(".task");
    if (!task) return;
    dragged = task;
    task.classList.add("dragging");
    event.dataTransfer.effectAllowed = "move";
    event.dataTransfer.setData("text/plain", task.dataset.taskId || task.id);
  }

  function onDragEnd(event) {
    const task = event.target.closest(".task");
    if (task) task.classList.remove("dragging");
    document
      .querySelectorAll(".slot.drag-over")
      .forEach((slot) => slot.classList.remove("drag-over"));
    dragged = null;
  }

  backlog.addEventListener("dragstart", onDragStart);
  backlog.addEventListener("dragend", onDragEnd);

  document.querySelectorAll('[data-drop-target="true"]').forEach((slot) => {
    slot.addEventListener("dragover", (event) => {
      event.preventDefault();
      slot.classList.add("drag-over");
      event.dataTransfer.dropEffect = "move";
    });

    slot.addEventListener("dragleave", () => {
      slot.classList.remove("drag-over");
    });

    slot.addEventListener("drop", (event) => {
      event.preventDefault();
      slot.classList.remove("drag-over");
      const task =
        dragged ||
        document.querySelector(
          `[data-task-id="${event.dataTransfer.getData("text/plain")}"]`
        );
      if (!task) return;

      const body = slot.querySelector('[data-role="slot-body"]');
      body.innerHTML = "";
      const card = document.createElement("div");
      card.className = "slot-card";
      card.dataset.testid = "scheduled-task";
      card.dataset.taskId = task.dataset.taskId;
      card.innerHTML =
        `<span>${task.dataset.title}</span>` +
        `<span>${task.dataset.duration} min</span>`;
      body.appendChild(card);
      task.remove();
      setStatus(`Scheduled «${task.dataset.title}» at ${slot.dataset.hour}`);
    });
  });
})();
