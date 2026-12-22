import { beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { createJob, uploadSource } from "../services/api";
import JobCreatePage from "./JobCreatePage";

vi.mock("../services/api", () => ({
  createJob: vi.fn(),
  uploadSource: vi.fn()
}));

function renderCreatePage() {
  return render(
    <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <JobCreatePage />
    </MemoryRouter>
  );
}

async function completeBrief(user) {
  await user.type(screen.getByTestId("brief-objective"), "Explain the quarterly outlook");
  await user.type(screen.getByTestId("brief-audience"), "Executive leadership");
  await user.type(screen.getByTestId("brief-topic"), "Quarterly outlook");
  await user.type(screen.getByTestId("brief-intended-use"), "Board discussion");
  await user.type(screen.getByTestId("brief-slide-count"), "8");
  await user.type(screen.getByTestId("brief-tone"), "Clear and concise");
}

describe("JobCreatePage", () => {
  beforeEach(async () => {
    vi.clearAllMocks();
    uploadSource.mockResolvedValue({ id: "asset-1" });
  });

  it("renders the create workflow and reports required-field validation without submitting", async () => {
    const user = userEvent.setup();
    renderCreatePage();

    expect(await screen.findByRole("heading", { name: "Create presentation" })).toBeInTheDocument();
    await user.click(await screen.findByTestId("job-create-submit"));

    expect(await screen.findByText("Enter the presentation objective.")).toBeInTheDocument();
    expect(await screen.findByText("Enter a slide count or presentation duration.")).toBeInTheDocument();
    expect(createJob).not.toHaveBeenCalled();
  });

  it("shows the created presentation identifier and status after a successful submission", async () => {
    const user = userEvent.setup();
    createJob.mockResolvedValue({
      id: "job-123",
      status: "queued",
      current_stage: "brief_received"
    });
    renderCreatePage();

    await completeBrief(user);
    await user.click(await screen.findByTestId("job-create-submit"));

    expect(await screen.findByRole("heading", { name: "Presentation created" })).toBeInTheDocument();
    expect(await screen.findByTestId("created-job-id")).toHaveTextContent("job-123");
    expect(await screen.findByTestId("created-job-status")).toHaveTextContent("queued");
    expect(createJob).toHaveBeenCalledWith(expect.objectContaining({
      objective: "Explain the quarterly outlook",
      audience: "Executive leadership",
      topic: "Quarterly outlook",
      intended_use: "Board discussion",
      slide_count: 8,
      duration_minutes: null,
      tone: "Clear and concise",
      language: "English",
      aspect_ratio: "16:9",
      output_format: "pptx"
    }));
  });

  it("disables submission while the create request is pending and recovers on success", async () => {
    const user = userEvent.setup();
    let finishCreate;
    createJob.mockReturnValue(new Promise((resolve) => {
      finishCreate = resolve;
    }));
    renderCreatePage();

    await completeBrief(user);
    await user.click(await screen.findByTestId("job-create-submit"));

    const pendingButton = await screen.findByRole("button", { name: "Creating presentation…" });
    expect(pendingButton).toBeDisabled();
    finishCreate({ id: "job-456", status: "queued", current_stage: "brief_received" });

    expect(await screen.findByTestId("created-job-id")).toHaveTextContent("job-456");
    expect(await screen.findByRole("button", { name: "Create presentation" })).toBeEnabled();
  });
});
