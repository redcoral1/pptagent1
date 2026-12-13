import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import ProjectSetup from "../pages/ProjectSetup";
import * as api from "../services/api";

vi.mock("../services/api", () => ({
  createProject: vi.fn(),
  getErrorMessage: (error, fallback) => error?.message || fallback
}));

afterEach(async () => {
  cleanup();
});

beforeEach(async () => {
  vi.clearAllMocks();
});

describe("ProjectSetup", () => {
  it("shows the setup heading and the English, 10–15 slide, optional appendix defaults", async () => {
    render(
      <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <ProjectSetup />
      </MemoryRouter>
    );

    expect(await screen.findByRole("heading", { name: "Create project" })).toBeInTheDocument();
    expect(await screen.findByTestId("project-language")).toHaveValue("English");
    expect(await screen.findByTestId("slide-count-min")).toHaveValue(10);
    expect(await screen.findByTestId("slide-count-max")).toHaveValue(15);
    expect(await screen.findByTestId("appendix-preference")).toHaveValue("optional");
  });

  it("validates required project settings without calling the API", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <ProjectSetup />
      </MemoryRouter>
    );

    expect(await screen.findByRole("heading", { name: "Create project" })).toBeInTheDocument();
    await user.click(await screen.findByTestId("project-save"));

    expect(await screen.findByText("Enter a project name.")).toBeInTheDocument();
    expect(await screen.findByText("Enter the presentation purpose.")).toBeInTheDocument();
    expect(await screen.findByText("Enter the intended audience.")).toBeInTheDocument();
    expect(api.createProject).not.toHaveBeenCalled();
  });

  it("submits the selected settings and visibly confirms a created project", async () => {
    const user = userEvent.setup();
    api.createProject.mockResolvedValue({
      id: "project-123",
      name: "Quarterly outlook",
      workflow_stage: "setup",
      status: "active"
    });

    render(
      <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <ProjectSetup />
      </MemoryRouter>
    );

    expect(await screen.findByRole("heading", { name: "Create project" })).toBeInTheDocument();
    await user.type(await screen.findByTestId("project-name"), "Quarterly outlook");
    await user.type(await screen.findByTestId("project-purpose"), "Review the quarterly results");
    await user.type(await screen.findByTestId("project-audience"), "Executive team");
    await user.type(await screen.findByTestId("presentation-type"), "Quarterly review");
    await user.type(await screen.findByTestId("must-include-topics"), "Revenue\nMarket outlook");
    await user.type(await screen.findByTestId("project-exclusions"), "Unverified projections");
    await user.click(await screen.findByTestId("project-save"));

    expect(await screen.findByRole("status")).toHaveTextContent("Project created.");
    expect(await screen.findByRole("link", { name: "Open project" })).toHaveAttribute("href", "/projects/project-123");
    expect(api.createProject).toHaveBeenCalledWith({
      name: "Quarterly outlook",
      description: null,
      settings: {
        purpose: "Review the quarterly results",
        audience: "Executive team",
        slide_count_min: 10,
        slide_count_max: 15,
        tone: "professional",
        language: "English",
        presentation_type: "Quarterly review",
        must_include_topics: ["Revenue", "Market outlook"],
        exclusions: ["Unverified projections"],
        appendix_preference: "optional"
      }
    });
  });
});
