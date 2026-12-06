import { test, expect } from "@playwright/test";

test("drag backlog task onto a time slot", async ({ page }) => {
  await page.goto("/");

  const task = page.getByTestId("task-prepare-brief");
  const slot = page.getByTestId("slot-10");

  await expect(task).toBeVisible();
  await expect(slot).toBeVisible();

  await task.dragTo(slot);

  await expect(page.getByTestId("backlog-list")).not.toContainText(
    "Prepare client brief"
  );
  await expect(slot.getByTestId("scheduled-task")).toContainText(
    "Prepare client brief"
  );
  await expect(page.getByTestId("status")).toContainText("10:00");
});
