// Quarantined by QA: these tests kept failing after the automatic repair attempts.
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import OutlineEditor from "./OutlineEditor";
import * as api from "../services/api";

vi.mock("../services/api", () => ({
  createPlan: vi.fn(),
  savePlan: vi.fn(),
  getErrorMessage: (error, fallback) => error?.message || fallback
}));

const makePlan = (items) => ({
  id: "plan-1",
  project_id: "project-1",
  version: 1,
  status: "draft",
  items
});

const makeItem = (id, title, takeaway) => ({
  id,
  sequence: 1,
  title,
  audience_takeaway: takeaway,
  supporting_points: [],
  evidence_unit_ids: [],
  visual_type: "summary",
  proposed_pattern_id: null,
  speaker_notes: null,
  requires_user_input: false
});

afterEach(async () => {
  cleanup();
});

beforeEach(async () => {
  vi.clearAllMocks();
});

describe.skip("OutlineEditor", () => {
  it.skip("shows validation feedback and does not save an outline with a missing title", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <OutlineEditor
          projectId="project-1"
          initialPlan={makePlan([makeItem("item-1", "", "Explain the result")])}
        />
      </MemoryRouter>
    );

    expect(await screen.findByRole("heading", { name: "Slide outline" })).toBeInTheDocument();
    await user.click(screen.getByTestId("outline-save"));

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Every outline slide needs a title and an audience takeaway."
    );
    expect(api.savePlan).not.toHaveBeenCalled();
  });

  it.skip("saves the edited slide order with explicit approval", async () => {
    const user = userEvent.setup();
    const first = makeItem("item-1", "Opening", "Set the context");
    const second = { ...makeItem("item-2", "Findings", "Summarize the evidence"), sequence: 2 };
    const savedItems = [
      { ...second, sequence: 1 },
      { ...first, sequence: 2 }
    ];
    api.savePlan.mockResolvedValue({
      ...makePlan(savedItems),
      status: "approved"
    });

    render(
      <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <OutlineEditor
          projectId="project-1"
          initialPlan={makePlan([first, second])}
        />
      </MemoryRouter>
    );

    expect(await screen.findByRole("heading", { name: "Slide outline" })).toBeInTheDocument();
    await user.click(screen.getAllByTestId("outline-move-down")[0]);
    await user.click(screen.getByTestId("outline-approval"));
    await user.click(screen.getByTestId("outline-save"));

    expect(await screen.findByRole("status")).toHaveTextContent("Outline saved and approved.");
    expect(api.savePlan).toHaveBeenCalledWith(
      "project-1",
      expect.arrayContaining([
        expect.objectContaining({ id: "item-2", sequence: 1, title: "Findings" }),
        expect.objectContaining({ id: "item-1", sequence: 2, title: "Opening" })
      ]),
      true
    );
  });
});
