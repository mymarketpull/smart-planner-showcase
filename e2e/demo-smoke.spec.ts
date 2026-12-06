import { test, expect } from "@playwright/test";

test("demo page shows brand and backlog", async ({ page }) => {
  await page.goto("/");

  await expect(page.getByTestId("app-brand")).toHaveText("Smart Planner");
  await expect(page.getByTestId("backlog-list").locator(".task")).toHaveCount(2);
  await expect(page.getByTestId("slot-09")).toBeVisible();
  await expect(page.getByTestId("status")).toHaveText("Ready");
});
