import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import SlidePreview from "./SlidePreview";
import * as api from "../services/api";

vi.mock("../services/api", () => ({
  listRunSlides: vi.fn(),
  regenerateSlide: vi.fn(),
  getErrorMessage: (error, fallback) => error?.message || fallback
}));

afterEach(async () => {
  cleanup();
});

beforeEach(async () => {
  vi.clearAllMocks();
});

const renderPreview = () => render(
  <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
    <SlidePreview projectId="project-1" runId="run-1" />
  </MemoryRouter>
);

describe("SlidePreview", () => {
  it("renders fetched slide content, citation provenance, and quality findings", async () => {
    api.listRunSlides.mockResolvedValue({
      items: [{
        id: "slide-1",
        sequence: 1,
        slide_content: { headline: "Revenue grew 12%", takeaway: "Growth exceeded the prior period" },
        grounding_status: "supported",
        citations: [{
          id: "citation-1",
          claim_text: "Revenue grew 12%",
          source_location: { page: 4, section: "Results" },
          claim_status: "supported"
        }],
        findings: [{
          id: "finding-1",
          finding_type: "grounding",
          severity: "low",
          message: "Claim has supporting evidence",
          review_status: "reviewed"
        }]
      }]
    });

    renderPreview();

    expect(await screen.findByRole("heading", { name: "Slide previews" })).toBeInTheDocument();
    expect(await screen.findByText("Revenue grew 12%")).toBeInTheDocument();
    expect(await screen.findByText("page: 4 · section: Results")).toBeInTheDocument();
    expect(await screen.findByText("Claim has supporting evidence")).toBeInTheDocument();
    expect(await screen.findByText("Growth exceeded the prior period")).toBeInTheDocument();
  });

  it("shows an empty state when the selected run has no slides", async () => {
    api.listRunSlides.mockResolvedValue({ items: [] });

    renderPreview();

    expect(await screen.findByText("No slide previews are available for this run yet.")).toBeInTheDocument();
    expect(api.listRunSlides).toHaveBeenCalledWith("project-1", "run-1");
  });

  it("displays request failures and submits a selected-slide regeneration", async () => {
    const user = userEvent.setup();
    api.listRunSlides.mockResolvedValue({
      items: [{
        id: "slide-9",
        sequence: 2,
        slide_content: { headline: "Operating priorities" },
        grounding_status: "supported",
        citations: [],
        findings: []
      }]
    });
    api.regenerateSlide.mockResolvedValue({ id: "run-2" });

    renderPreview();

    expect(await screen.findByText("Operating priorities")).toBeInTheDocument();
    await user.type(await screen.findByTestId("slide-change-instruction"), "Clarify the priority order");
    await user.click(await screen.findByTestId("slide-update-dependents"));
    await user.click(await screen.findByRole("button", { name: "Regenerate slide 2" }));

    expect(await screen.findByRole("status")).toHaveTextContent("Regeneration accepted as run run-2.");
    expect(api.regenerateSlide).toHaveBeenCalledWith("project-1", "slide-9", {
      update_dependent_slides: true,
      change_instruction: "Clarify the priority order"
    });

    cleanup();
    api.listRunSlides.mockRejectedValue(new Error("Slide service unavailable."));
    renderPreview();

    expect(await screen.findByRole("alert")).toHaveTextContent("Slide service unavailable.");
  });
});
