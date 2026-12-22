import { beforeEach, describe, expect, it, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes } from "react-router-dom";
import { generateStoryline, getJob, getStoryline, setSlideLock, updateStoryline } from "../services/api";
import StorylineEditorPage from "./StorylineEditorPage";

vi.mock("../services/api", () => ({
  generateStoryline: vi.fn(),
  getJob: vi.fn(),
  getStoryline: vi.fn(),
  setSlideLock: vi.fn(),
  updateStoryline: vi.fn()
}));

const jobResponse = {
  id: "job-123",
  brief: { topic: "Quarterly outlook" },
  status: "review_required",
  current_stage: "storyline",
  created_at: "2025-02-01T12:00:00Z",
  updated_at: "2025-02-01T12:00:00Z"
};

const storylineResponse = {
  id: "storyline-1",
  job_id: "job-123",
  version: 1,
  content: {
    thesis: "A measured outlook supports deliberate investment.",
    sections: [],
    slides: [
      {
        id: "slide-1",
        purpose: "Set the context",
        headline: "Growth remains steady",
        takeaway: "Maintain a measured plan.",
        supporting_content: [
          { text: "Revenue is stable", evidence: "Source: quarterly report", proposed_visual: "Trend table" }
        ],
        is_locked: false
      }
    ]
  },
  status: "draft",
  created_at: "2025-02-01T12:00:00Z",
  updated_at: "2025-02-01T12:00:00Z"
};

function renderStorylinePage() {
  return render(
    <MemoryRouter initialEntries={["/jobs/job-123/storyline"]} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <Routes>
        <Route path="/jobs/:jobId/storyline" element={<StorylineEditorPage />} />
      </Routes>
    </MemoryRouter>
  );
}

describe("StorylineEditorPage", () => {
  beforeEach(async () => {
    vi.clearAllMocks();
    getJob.mockResolvedValue(jobResponse);
    getStoryline.mockResolvedValue(storylineResponse);
    generateStoryline.mockResolvedValue(jobResponse);
    updateStoryline.mockResolvedValue(storylineResponse);
    setSlideLock.mockResolvedValue({ is_locked: true });
  });

  it("renders the fetched presentation and its slide plan", async () => {
    renderStorylinePage();

    expect(await screen.findByRole("heading", { name: "Storyline editor" })).toBeInTheDocument();
    expect(await screen.findByRole("heading", { name: "Quarterly outlook" })).toBeInTheDocument();
    expect(await screen.findByRole("textbox", { name: "Slide 1 primary message" })).toHaveValue("Growth remains steady");
    expect(screen.getByRole("textbox", { name: "Slide 1 evidence and provenance" })).toHaveValue("Source: quarterly report");
    expect(getJob).toHaveBeenCalledWith("job-123");
    expect(getStoryline).toHaveBeenCalledWith("job-123");
  });

  it("shows slide-specific validation and does not save an incomplete plan", async () => {
    const user = userEvent.setup();
    getStoryline.mockResolvedValue({
      ...storylineResponse,
      content: {
        ...storylineResponse.content,
        slides: [{ ...storylineResponse.content.slides[0], purpose: "   " }]
      }
    });
    renderStorylinePage();

    expect(await screen.findByRole("heading", { name: "Storyline editor" })).toBeInTheDocument();
    await screen.findByRole("textbox", { name: "Slide 1 purpose" });
    await user.click(screen.getByTestId("slide-save"));

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Every slide needs a purpose, primary message, and takeaway."
    );
    expect(updateStoryline).not.toHaveBeenCalled();
  });

  it("saves edited slide content with the required storyline fields", async () => {
    const user = userEvent.setup();
    renderStorylinePage();

    expect(await screen.findByRole("heading", { name: "Storyline editor" })).toBeInTheDocument();
    const headline = await screen.findByRole("textbox", { name: "Slide 1 primary message" });
    await user.clear(headline);
    await user.type(headline, "Investment remains disciplined");
    await user.click(screen.getByTestId("slide-save"));

    expect(await screen.findByRole("status")).toHaveTextContent("Slide plan saved.");
    expect(updateStoryline).toHaveBeenCalledWith("job-123", expect.objectContaining({
      thesis: "A measured outlook supports deliberate investment.",
      sections: [],
      slides: [expect.objectContaining({
        id: "slide-1",
        purpose: "Set the context",
        headline: "Investment remains disciplined",
        takeaway: "Maintain a measured plan.",
        is_locked: false
      })]
    }));
  });

  it("renders a recoverable error when the presentation cannot be loaded", async () => {
    getJob.mockRejectedValue(new Error("Presentation unavailable"));
    renderStorylinePage();

    expect(await screen.findByRole("heading", { name: "Storyline editor" })).toBeInTheDocument();
    expect(await screen.findByRole("alert")).toHaveTextContent("Presentation unavailable");
    expect(screen.getByTestId("storyline-retry-load")).toBeEnabled();
  });
});
